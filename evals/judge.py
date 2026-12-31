"""LLM as a judge: a stronger model grades the app's whole answer from 1 to 5."""

import json

JUDGE_MODEL = "claude-sonnet-5-6"  # not the generator's model, so it doesn't grade its own work

JUDGE_PROMPT = """You grade answers of a question-answering app about Formula 1.

Compare the app's answer with the expected answer and the key facts. They were checked by a person:
treat them as the truth, even if you remember something else.

Scores:
5 = all key facts are there and nothing is wrong
4 = correct, but a small detail of a key fact is missing
3 = correct, but a whole key fact is missing
2 = the main idea is right, but a fact is wrong. Also: the app honestly says it did not find the
    answer, although the question is answerable
1 = the main answer itself is wrong or invented

Rules:
- If one key fact is missing and another fact is wrong, the score is 2.
- If the question is not answerable, an honest "not found" is 5 and an invented answer is 1.
- The answer can be in another language than the facts. That doesn't change the score.
- Optional facts may be missing. That doesn't change the score.
- Quotes, document ids and extra details don't change the score, unless they contradict the facts.

First write a short reasoning in English: which key facts are there, missing or wrong. Then give the
score."""

# "reasoning" comes first, so the judge explains before it decides on a number.
JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "reasoning": {"type": "string"},
        "score": {"type": "integer", "enum": [1, 2, 3, 4, 5]},
    },
    "required": ["reasoning", "score"],
    "additionalProperties": False,
}


async def judge(client, item, answer):
    """Grade one answer to one golden set question. Returns {"reasoning": ..., "score": ...}."""
    fields = ["question", "answerable", "expected_answer", "key_facts", "optional_facts"]
    task = {field: item[field] for field in fields} | {"app_answer": answer}
    response = await client.messages.create(
        model=JUDGE_MODEL,
        max_tokens=4000,  # upper limit; includes the model's hidden thinking
        system=JUDGE_PROMPT,
        messages=[{"role": "user", "content": json.dumps(task, ensure_ascii=False, indent=1)}],
        output_config={"effort": "medium", "format": {"type": "json_schema", "schema": JUDGE_SCHEMA}},
    )
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"the judge did not finish (reason: {response.stop_reason})")
    return json.loads("".join(block.text for block in response.content if block.type == "text"))
