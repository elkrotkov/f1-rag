"""Run the app on the golden set and score the retriever, the generator and the whole answer.

Retriever  (finds the documents):   RAGAS context recall and context precision, needed documents found
Generator  (writes the answer):     RAGAS faithfulness
Whole answer:                       LLM judge, 1 to 5

The judge and the free checks run on every question. RAGAS is about 90% of the price of a full
evaluation, so it runs only where something looks wrong: the judge gave less than 5, a needed
document was missed, or the app said "not found" although the data has the answer. There it shows
which part is at fault, the retriever or the generator.

Run:  python evals/run_evals.py my-run               saves results/my-run.json and results/my-run.md
      python evals/run_evals.py my-run --full-ragas  RAGAS on every question, for the final result
      python evals/run_evals.py my-run --skip-ragas  no RAGAS at all
      python evals/run_evals.py my-run --rescore     scores the saved answers again, without the app
It costs money, so it shows an estimate and asks first (--yes skips the question).
"""

import argparse
import asyncio
import json
import math
import os
import sys
from datetime import date
from pathlib import Path

os.environ["RAGAS_DO_NOT_TRACK"] = "true"  # before importing ragas: send no usage statistics

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import ask  # noqa: E402  (first: it imports torch before faiss)

import anthropic  # noqa: E402
from dotenv import load_dotenv  # noqa: E402
from ragas.llms import llm_factory  # noqa: E402
from ragas.metrics.collections import ContextPrecision, ContextRecall, Faithfulness  # noqa: E402

import costs  # noqa: E402
from judge import JUDGE_MODEL, judge  # noqa: E402

RAGAS_MODEL = JUDGE_MODEL
PRECISION_DOCS = 10  # context precision costs one call per document, so score only the first ones
RAGAS_SCORES = ["context_recall", "context_precision", "faithfulness"]
ESTIMATE = {"app": 0.001, "ragas": 0.035, "judge": 0.004}  # dollars per question, from the first run


def run_app(item):
    """Ask the app one question. Keep everything the scores need."""
    costs.part.set("app")
    try:
        result = ask.answer_question(item["question"])
    except ask.AskError as e:
        sys.exit(str(e))
    return {
        "id": item["id"],
        "answer": result["answer"],
        "found": result["found"],
        "found_first": result["found_first"],
        "filter": ask.describe(result["filters"]),
        "second_try": result["widened"],
        # The documents exactly as the generator read them, best first.
        "doc_ids": [d["id"] for d in result["docs"]],
        "contexts": [f'<document id="{d["id"]}">\n{d["text"]}\n</document>' for d in result["docs"]],
    }


def needed_docs_found(item, run):
    """Free check, no LLM: did the retriever find the needed documents, and at which places?

    needed_docs is a list of groups: every group is needed, one document from each group is enough.
    """
    groups = item["needed_docs"]
    places = {i: run["doc_ids"].index(i) + 1 if i in run["doc_ids"] else None for g in groups for i in g}
    return {"ok": all(any(places[i] for i in group) for group in groups), "places": places}


def app_found_it(item, run):
    """Free check, no LLM: did the app itself say that it found the answer?

    "n/a" if the data has no answer to find. Anything but "yes" or "n/a" looks wrong.
    """
    if not item["answerable"]:
        return "n/a"
    if not run["found"]:
        return "NO"
    # Older results don't have found_first. There, a second try means that the first one failed.
    return "yes" if run.get("found_first", not run["second_try"]) else "2nd try only"


def logged(llm, log):
    """Remember what RAGAS gets back from the LLM, so we can see why a score is low."""
    original = llm.agenerate

    async def agenerate(prompt, response_model):
        output = await original(prompt, response_model)
        log.append(output.model_dump())
        return output

    llm.agenerate = agenerate
    return llm


async def ragas_score(client, metric, **inputs):
    """One RAGAS score from 0 to 1. A failed or undefined score is reported as such, never as 0."""
    costs.part.set("ragas")
    log = []
    llm = llm_factory(RAGAS_MODEL, provider="anthropic", client=client, max_tokens=8000,
                      output_config={"effort": "low"})
    try:
        value = (await metric(llm=logged(llm, log)).ascore(**inputs)).value
        return {"score": "NaN" if math.isnan(value) else round(value, 2), "details": log}
    except Exception as e:
        return {"score": f"failed: {type(e).__name__}: {e}"[:300], "details": log}


async def judge_score(client, item, run):
    costs.part.set("judge")
    try:
        return await judge(client, item, run["answer"])
    except Exception as e:
        return {"score": f"failed: {type(e).__name__}: {e}"[:300], "reasoning": ""}


def ragas_jobs(client, item, run):
    """The RAGAS scores that make sense for this answer. The others are "n/a"."""
    question, expected, contexts = item["question"], item["expected_answer"], run["contexts"]
    jobs = {}
    # The retriever can only be scored if the data has an answer to find.
    if item["answerable"]:
        jobs["context_recall"] = lambda: ragas_score(
            client, ContextRecall, user_input=question, reference=expected,
            retrieved_contexts=contexts)
        jobs["context_precision"] = lambda: ragas_score(
            client, ContextPrecision, user_input=question, reference=expected,
            retrieved_contexts=contexts[:PRECISION_DOCS])
    # "I didn't find it" makes no claims about Formula 1, so there is nothing to check in it.
    if run["found"]:
        jobs["faithfulness"] = lambda: ragas_score(
            client, Faithfulness, user_input=question, response=run["answer"],
            retrieved_contexts=contexts)
    return jobs


async def score(client, item, run, ragas_mode):
    """All scores for one answer. ragas_mode is "needed", "full" or "skip"."""
    run["needed_docs"] = needed_docs_found(item, run) if item["answerable"] else None
    run["app_found_it"] = app_found_it(item, run)
    judged = await judge_score(client, item, run)

    # A judge call that failed also counts as "looks wrong".
    missed = run["needed_docs"] is not None and not run["needed_docs"]["ok"]
    not_found = run["app_found_it"] not in ("yes", "n/a")
    looks_wrong = judged["score"] != 5 or missed or not_found
    use_ragas = ragas_mode == "full" or (ragas_mode == "needed" and looks_wrong)

    jobs = ragas_jobs(client, item, run)
    old = run.get("scores", {})  # from an earlier scoring of the same answer, if there was one
    scores = {name: {"score": "n/a"} for name in RAGAS_SCORES}
    if use_ragas:
        scores |= dict(zip(jobs, await asyncio.gather(*(job() for job in jobs.values()))))
    else:
        scores |= {name: old.get(name, {"score": "not run"}) for name in jobs}
    run["scores"] = scores | {"judge": judged}


async def score_all(golden, runs, ragas_mode):
    async with anthropic.AsyncAnthropic(max_retries=4) as client:
        await asyncio.gather(*(score(client, golden[run["id"]], run, ragas_mode) for run in runs))


def to_markdown(name, golden, runs):
    lines = [
        f"# Evaluation: {name}", "",
        f"- Date: {date.today()}",
        f"- Generator: `{ask.LLM_MODEL}`. Judge and RAGAS: `{RAGAS_MODEL}`",
        "- RAGAS (recall, precision, faithfulness): \"not run\" = skipped to save money, "
        "\"n/a\" = makes no sense for this question",
        f"- Context precision covers only the first {PRECISION_DOCS} documents",
        f"- Cost of this run: {costs.report()}", "",
        "| Question | Second try | App says found | Retriever: needed docs | Retriever: recall "
        "| Retriever: precision | Generator: faithfulness | Judge (1-5) |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for run in runs:
        s, needed = run["scores"], run["needed_docs"]
        docs = "n/a" if needed is None else "found" if needed["ok"] else "MISSED"
        lines.append(
            f"| {golden[run['id']]['question']} | {'yes' if run['second_try'] else 'no'} "
            f"| {run['app_found_it']} | {docs} "
            f"| {s['context_recall']['score']} | {s['context_precision']['score']} "
            f"| {s['faithfulness']['score']} | {s['judge']['score']} |"
        )
    for run in runs:
        needed = run["needed_docs"]
        places = ", ".join(f"`{i}`: {p or 'missing'}" for i, p in needed["places"].items()) if needed else "n/a"
        lines += [
            "", f"## {golden[run['id']]['question']}", "",
            f"- Answer: {' '.join(run['answer'].split())}",
            f"- Expected: {golden[run['id']]['expected_answer']}",
            f"- Filter: {run['filter']}",
            f"- Documents read: {len(run['doc_ids'])}. Places of the needed ones: {places}",
            f"- Judge: {run['scores']['judge']['score']}. {run['scores']['judge']['reasoning']}",
        ]
    return "\n".join(lines) + "\n"


def estimate(count, ragas_mode, rescore):
    """What the run will cost, roughly. By default that depends on how many answers look wrong."""
    base = count * (ESTIMATE["judge"] + (0 if rescore else ESTIMATE["app"]))
    most = base + count * ESTIMATE["ragas"]
    cost = {
        "skip": f"${base:.2f}",
        "full": f"${most:.2f}",
        "needed": f"${base:.2f} if every answer is good, up to ${most:.2f} if all need RAGAS",
    }
    return f"{count} questions, estimated cost {cost[ragas_mode]}"


def main():
    parser = argparse.ArgumentParser(description="Evaluate the app on the golden set.")
    parser.add_argument("name", help="name of the result files in results/")
    parser.add_argument("--rescore", action="store_true", help="score the saved answers again")
    ragas = parser.add_mutually_exclusive_group()
    ragas.add_argument("--full-ragas", action="store_true", help="RAGAS on every question")
    ragas.add_argument("--skip-ragas", action="store_true", help="no RAGAS at all")
    parser.add_argument("--only", nargs="+", metavar="ID", help="only these golden set questions")
    parser.add_argument("--budget", type=float, default=0.40, help="stop at this many dollars")
    parser.add_argument("--yes", action="store_true", help="don't ask before spending")
    args = parser.parse_args()

    lines = (ROOT / "evals" / "golden_set.jsonl").read_text(encoding="utf-8").splitlines()
    golden = {item["id"]: item for item in map(json.loads, lines)}
    chosen = [golden[i] for i in args.only or golden]
    json_file = ROOT / "results" / f"{args.name}.json"

    ragas_mode = "full" if args.full_ragas else "skip" if args.skip_ragas else "needed"

    print(estimate(len(chosen), ragas_mode, args.rescore) + f", limit ${args.budget:.2f}")
    if not args.yes and input("Go on? [y/N] ").strip().lower() != "y":
        sys.exit("Nothing was spent.")

    load_dotenv(ROOT / ".env", override=True)  # the API key
    costs.track(args.budget)

    if args.rescore:
        runs = json.loads(json_file.read_text(encoding="utf-8"))
    else:
        runs = [run_app(item) for item in chosen]
        # Save the answers before scoring, so they aren't lost if scoring fails.
        json_file.write_text(json.dumps(runs, ensure_ascii=False, indent=1), encoding="utf-8")

    to_score = [run for run in runs if golden[run["id"]] in chosen]
    asyncio.run(score_all(golden, to_score, ragas_mode))
    json_file.write_text(json.dumps(runs, ensure_ascii=False, indent=1), encoding="utf-8")
    report = to_markdown(args.name, golden, runs)
    json_file.with_suffix(".md").write_text(report, encoding="utf-8")
    print(report)
    print(f"Actual cost {costs.report()}")


if __name__ == "__main__":
    main()
