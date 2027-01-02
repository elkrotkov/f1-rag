# f1-rag

A question-answering assistant for **Formula 1** (three races and the 2023–2025 seasons so far;
the goal is 2020–2026), built step by step to learn modern AI engineering: RAG, retrieval
optimization, evaluation, MCP and multi-agent systems.

Example questions it should answer:
- What tyre compound did Max Verstappen use at the 2023 Miami GP?
- Which team was leading the constructors' standings at the 2024 Monaco GP?
- At which corner do drivers lose the most time at the 2025 Singapore GP?

> **Status:** all five stages (Homework 1 to 5) are done: `ask.py` answers questions from the
> Phase A dataset (264 documents) in the language they are asked in (tested in English and Russian)
> and shows its sources. Stage 2 added a metadata filter, a reranker and a second search. Stage 3
> added an [evaluation](#evaluation) with 20 questions, RAGAS and an LLM judge. Stage 4 added an
> [MCP server](#mcp-server), so Claude Code can use the app. Stage 5 added
> [four agents](#agents) that also use live data from two F1 websites and check their own answers, and
> an A2A server, so other agents can ask them. See [Test results](#test-results) for what works and
> what doesn't yet.

---

## Roadmap

Each stage lives on its own branch.

| Stage | Branch | What it adds | Status |
|---|---|---|---|
| 1. Basic RAG | `hw1` | Synthetic F1 dataset → embeddings → FAISS → LLM answer | ✅ done |
| 2. Better retrieval | `hw2-rerank-metadata` | Metadata filtering + reranker | ✅ done |
| 3. Evaluation | `hw3-evals` | Golden set, RAGAS metrics, LLM-as-a-Judge | ✅ done |
| 4. MCP server | `hw4-mcp-server` | MCP server with two tools: ask for an answer, or search the documents | ✅ done |
| 5. Multi-agent | `hw5-agents` | Grounding → Search → REST API → Validation agents, A2A server | ✅ done |

---

## How it works

```
index.py (once, and again after every dataset change):
data/f1_docs.jsonl → embed each doc (multilingual-e5-small) → FAISS index in index/

ask.py (for every question):
try 1: question → Haiku picks a filter → FAISS top 20 → reranker → best 5 → Haiku → answer + sources
try 2, only if the answer wasn't found:
       no filter → all 264 docs → reranker → best 40 → Haiku → answer + sources, or "not found"
```

- **Metadata filter:** Haiku reads the question and picks values for season, race, document type,
  driver and so on. Only documents that fit are searched. If none fit, the filter is ignored.
  Race reports and incidents are always searched together, because they tell parts of the same story.
- **Reranker:** FAISS compares vectors that were made separately. The reranker reads the question
  and a document together, so it sorts them more accurately, but it is slower.
- **Second try:** a wrong filter can hide the right document, and the reranker can place it too low.
  So if Haiku says the answer isn't there, `ask.py` searches everything once more. It never tries
  a third time.
- **Grounded answers:** the LLM is told to use only the documents it gets and to say so when they
  don't contain the answer.
- **Sources:** each fact comes with a quote and a document id, and `ask.py` links every cited
  document to its line in `data/f1_docs.jsonl` on GitHub. If an answer names no source, `ask.py`
  asks once more, and prints a warning if there is still none.
- **Language:** the answer is in the language of the question; quotes stay in English, like the
  documents.

## Tech stack

| Part | Choice |
|---|---|
| Language | Python 3.13 |
| Environment | [uv](https://docs.astral.sh/uv/) |
| Embeddings | `intfloat/multilingual-e5-small` via sentence-transformers (free, runs locally) |
| Vector store | FAISS (local) |
| Reranker | `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1` via sentence-transformers (free, runs locally) |
| LLM for filters and answers | Claude Haiku 5.5 (`claude-haiku-5-5`) via the Anthropic API (paid) |
| MCP server | [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) 2.4.1, stdio |
| Agents | [LangGraph](https://github.com/langchain-ai/langgraph) 1.3.6 |
| Live F1 data | [Jolpica-F1](https://github.com/jolpica/jolpica-f1) and [OpenF1](https://openf1.org/) APIs (free, no key) |
| Agent-to-agent server | [A2A Python SDK](https://github.com/a2aproject/a2a-python) 1.4.1, JSON-RPC over HTTP |
| Evaluation | [RAGAS](https://docs.ragas.io/) 0.4.4 and an LLM judge, both with Claude Sonnet 5.6 (`claude-sonnet-5-6`, paid) |

**Why this embedding model:** in a small test (10 questions per language), `bge-small-en-v1.5` put
the right document in the top 5 for only 2 of 10 Russian questions and `multilingual-e5-small` for
10 of 10; in English both scored 10 of 10.

**Why this reranker:** it understands Russian and is small (about 0.5 GB). The bigger
`BAAI/bge-reranker-v2-m3` (2.1 GB) needed too much memory on the 8 GB test Mac, so its test was
stopped. Its quality on these questions is unknown.

## When to use what

- **Metadata filter:** use it when the question names exact facts, such as a year, race or driver.
  It is fast and removes similar documents from other races. A wrong filter hides the answer, so it
  needs a fallback.
- **Reranker:** use it when many candidates look similar and their order matters. It is more
  accurate than comparing vectors but slower, so it normally gets a short list. It judges how
  relevant a document is; it doesn't reason about the answer.
- **Chain of Thought** (asking the LLM to work step by step): use it when the right documents are
  already found and the answer needs several steps, such as comparing or counting. It can't repair a
  failed search, and it costs more tokens and time. This project doesn't add an explicit Chain of
  Thought prompt.

---

## Dataset

`data/f1_docs.jsonl`: one document per line:

```json
{"id": "2023-miami-tyre-strategy-max-verstappen",
 "text": "Tyre strategy of Max Verstappen (Red Bull Racing) at the 2023 Miami Grand Prix. ...",
 "metadata": {"doc_type": "tyre_strategy", "season": 2023, "seasons": [2023], "round": 5,
              "grand_prix": "Miami", "circuit": "Miami International Autodrome", "country": "USA",
              "drivers": ["Max Verstappen"], "teams": ["Red Bull Racing"], "source": "synthetic"}}
```

**Document types (14):** `driver_profile`, `team_profile`, `car_spec`, `regulations`, `circuit`,
`circuit_corner`, `race_report`, `performance_analysis`, `weather`, `tyre_strategy`, `pit_stops`,
`qualifying`, `incidents`, `standings`.

**Design choices:**
- **Self-contained documents:** each doc names its driver, race and year in the text, so a
  retrieved doc makes sense on its own.
- **Metadata on every doc:** this enables filtering by season, race, driver or team (stage 2).
- **`seasons` range on static docs:** circuit layouts change (Singapore was shortened in 2023),
  so corner docs record which seasons they are valid for.
- **Canonical names:** full driver names and the official team name for each season, so
  filters never miss a doc because of spelling.

**Scope:**
- Phase A: 2023 Miami, 2024 Monaco, 2025 Singapore + season-level docs for 2023–2025.
- Phase B: all races 2020–2026.

> ⚠️ **The data is synthetic.** It's generated with an LLM (Claude Code): real, well-known facts
> where possible, plausible invented details otherwise. Every doc is marked
> `"source": "synthetic"`. Don't use it as a reference for real F1 results. The
> [agents](#agents) also get real data from the Jolpica-F1 and OpenF1 APIs while they answer; it isn't
> added to the dataset.

---

## Getting started

You need [uv](https://docs.astral.sh/uv/) and an Anthropic API key with some credit.

**1. Install**

```bash
git clone -b hw5-agents https://github.com/elkrotkov/f1-rag.git
cd f1-rag
uv venv --python 3.13
source .venv/bin/activate
uv pip install -r requirements.txt
```

**2. Add your API key:** create a file named `.env` in the project folder with this line. Git
ignores the file, so the key stays on your machine.

```
ANTHROPIC_API_KEY=your-key-here
```

**3. Build the index.** The first run downloads the embedding model (about 0.5 GB). The `index/`
folder is generated, so it isn't in git; run this again after every dataset change.

```bash
python index.py
```

**4. Ask a question.** The first run downloads the reranker (about 0.5 GB). Each question makes 2 to 4
paid Haiku calls, about $0.0005 in total, or $0.002 with a second try.

```bash
python ask.py "What tyre compound did Max Verstappen use at the 2023 Miami GP?"
```

To ask from Claude Code instead, see [MCP server](#mcp-server). To ask the four agents, see
[Agents](#agents).

### Dataset scripts

Rebuild and validate the dataset (standard library only, no packages needed):

```bash
python scripts/build_dataset.py
python scripts/validate_dataset.py
```

The dataset is rendered from structured fact tables (`scripts/facts_*.py`) through text
templates, so results, strategies, pit stops and standings always agree with each other. To fix
or extend the data, edit the facts and rebuild; don't edit `f1_docs.jsonl` by hand.

### Search check

Shows where the right document lands for 26 test questions. It makes one paid Haiku call per
question to get the filter.

```bash
python scripts/check_retrieval.py > results/my-check.md
```

### Evaluation run

Install the extra packages once, then run the evaluation. It shows an estimate and asks before it
spends anything.

```bash
uv pip install -r requirements-evals.txt
python evals/run_evals.py my-run
```

This saves `results/my-run.json` and `results/my-run.md`. Add these options after the name:

| Option | What it does |
|---|---|
| (none) | Judge and free checks on every question, RAGAS only where something looks wrong |
| `--full-ragas` | RAGAS on every question |
| `--skip-ragas` | No RAGAS at all |
| `--rescore` | Scores the saved answers again, without asking the app |
| `--only ID ...` | Only these questions from the golden set |
| `--budget 0.40` | Stops before spending more than this many dollars (0.40 is the default) |
| `--yes` | Doesn't ask before spending |

Measured cost: $0.11 and $0.17 for two default runs on all 20 questions, and $0.22 for RAGAS on every
question when the set had only 6. For `--full-ragas` on 20 questions, the script estimates $0.80, so it
needs `--budget 1`.

To test the judge itself on hand-written answers:

```bash
python evals/test_judge.py
```

---

## MCP server

[`mcp_server.py`](mcp_server.py) lets a host (an AI app such as Claude Code) use this project through
two tools:

| | `ask_f1` | `search_f1` |
|---|---|---|
| What it does | Runs the whole app, like `ask.py` | Only searches: filter, FAISS and reranker |
| Who writes the answer | Our generator (Claude Haiku) | The host's own model |
| Who picks the filter | Haiku | The host: season, Grand Prix, driver |
| Returns | Answer with quotes, sources with links, found or not, filter, second try or not | Up to 20 documents (5 by default) with id, full text, link and score |
| Cost for this project's API key | About $0.0005 per question, or $0.002 with a second try | Nothing; it works without a key |
| Best for | One factual question | Comparing, exploring, or when `ask_f1` found nothing |

Both tools only read. A wrong value, such as an unknown race, gives an error that lists the allowed
values, and the server keeps running.

**Why MCP and not a plain REST API:** with REST, every AI app needs its own code to call the API. An MCP
server describes its tools itself, so any MCP host can find them and its model can decide when to call
them.

**Transport:** this server uses **stdio**: the host starts it as a local process and talks to it through
stdin and stdout. So the server must never print to stdout, because extra text there can break the
messages; logs go to stderr. For a remote or shared server, MCP has **Streamable HTTP**. The older
HTTP+SSE transport is deprecated.

### Connect it

First do steps 1 to 3 of [Getting started](#getting-started); `ask_f1` also needs the key in `.env`.

**Claude Code:** open a session in the project's main folder and approve the `f1-rag` server when asked.
The settings are in [`.mcp.json`](.mcp.json). Then ask a Formula 1 question.

**Another MCP host:** add a stdio server with full paths:

```json
{
  "mcpServers": {
    "f1-rag": {
      "command": "/path/to/f1-rag/.venv/bin/python",
      "args": ["/path/to/f1-rag/mcp_server.py"]
    }
  }
}
```

I only tested Claude Code and the MCP SDK's own client.

### Speed

Measured on a Mac with 8 GB of memory:

| | Time |
|---|---|
| Server start | about 1 s |
| First call, which loads the models | 17 to 30 s |
| Later `search_f1` calls | 0.1 to 0.8 s |
| Later `ask_f1` calls | 3 to 6 s |

- **The models load at the first call, not at the start.** They need up to about 1 GB of memory, and
  Claude Code starts the server in every session in this folder, even if nobody asks about Formula 1. It
  also waits only 30 s for a server to start.
- **One call at a time:** a second call waits for the first, so the models never load twice.

### Only answers from our data

In one test, Claude Code found the right document, saw that it differed from what it remembered, and
searched the web. There are now two layers against this:

1. **A rule asks:** the tool descriptions and the server instructions tell the model to answer only from
   the tools, not from the web or memory, and to say so if there is no answer.
2. **A permission enforces:** [`.claude/settings.json`](.claude/settings.json) makes Claude Code refuse
   its `WebSearch` and `WebFetch` tools in this folder.

**What this doesn't cover:**
- The model can still answer from memory, read `data/f1_docs.jsonl` directly, or reach the web in
  another way, such as `curl` or a browser tool.
- The permission works only in Claude Code. Another host gets only the rule.
- It also blocks web lookups for coding help in this folder.

### Test the server

```bash
python scripts/check_mcp.py
```

This starts the server like a host does and tests search, filters, errors and parallel calls. It needs no
API key and costs nothing. Add `--schemas` to see the tools exactly as the host gets them.

**Which tool does the model choose?** I gave the real tool list to Claude Sonnet 5.6 through the API, 3
times per question, first with one-line descriptions and then with longer ones:

| Question | Short descriptions | Longer descriptions |
|---|---|---|
| Why did Hamilton lose a place at the end of the 2025 Singapore race? | `ask_f1` | `ask_f1` |
| Какие шины использовал Ферстаппен в Майами 2023? | `ask_f1` | `ask_f1` |
| Compare the tyre strategies of Verstappen and Pérez in Miami 2023. | ❌ `ask_f1` | ✅ `search_f1`, once per driver |
| Show me what documents you have about the Monaco circuit. | `search_f1` | `search_f1` |
| Who won the 2023 championship? | ❌ from memory | ✅ `ask_f1` |
| Who won the 2015 Monaco Grand Prix? (not in the data) | from memory | `ask_f1` |
| What's the capital of France? | no tool | no tool |

After the "only our data" rule was added, I offered a web search tool too. The model never chose it in 6
runs on three of these questions, and for the 2015 race it said that the documents don't cover it.

**Known limits:**
- **Tool choice was tested through the API, not in Claude Code.** With the short descriptions, Claude Code
  chose `search_f1` for the Hamilton question, unlike this test.
- **The server fails if you open the session in a subfolder,** such as `evals/`, because the paths in
  `.mcp.json` start from the folder of the session. Open the main folder.
- **`search_f1` has no document type filter,** so its results can be less exact than those of `ask_f1`.
- **The data has a known mistake:** it says Hamilton's penalty in Singapore 2025 was for "leaving the
  track and gaining an advantage". The
  [FIA decision](https://www.fia.com/system/files/decision-document/2025_singapore_grand_prix_-_infringement_-_car_44_-_leaving_the_track_without_a_justifiable_reason_multiple_times.pdf)
  says he left the track without a justifiable reason multiple times. The app repeats the mistake, and
  the evaluation gives that answer 5, because it checks answers against our data, not against real life.

---

## Agents

[`agents.py`](agents.py) answers a question with four agents. Each has one job, and they share their
results in one state. LangGraph runs them in this order:

```
question → Grounding → not about F1 → polite refusal
                     → about F1 → Search → REST API → Validation → good → answer + sources
                                    ↑                     ↓
                                    └─ rewritten question ┘  not good, 3 rounds at most
                                                          ↓
                                       still not good → "not enough data, please rephrase"
```

| Agent | What it does | LLM calls |
|---|---|---|
| Grounding | Decides whether the question is about Formula 1. If not, it refuses politely and nothing else runs | 1 |
| Search | Finds documents in our data with the filter, FAISS and the reranker. Later rounds look at all documents | 1 in round 1, then 0 |
| REST API | Gets facts from Jolpica-F1 (results, standings, calendar) and OpenF1 (tyres, pit stops, race control; 2023 and later) | 1 |
| Validation | Writes the answer, then checks it in a separate call | 2 |

- **What Validation checks:** the answer must match the user's original question, and the sources must
  support every fact in it. The code also rejects an answer that names no source or an invented one. An
  answer that fails is never shown.
- **The loop:** if the answer isn't good, Validation rewrites the question and Search starts again. The
  code counts the rounds, not the LLM. It stops early if there is no new question to try.
- **Which source wins:** if our documents and the websites disagree on a fact, the answer uses the
  website and says that our documents differ, because our data is synthetic. Explanations come from our
  documents.
- **The LLM never writes a URL.** It picks a kind of request, a season, a race and a driver. The code
  checks these values and builds the URL. If a website is down, the agents continue with the documents.

### Ask the agents

First do steps 1 to 3 of [Getting started](#getting-started).

```bash
python agents.py "Which tyres did Hamilton use in Singapore in 2025?"
```

This prints the answer, its sources and one line per round. To see all documents and facts too:

```bash
python agents.py --full "Lando top man?"
```

In my tests, a question with one round cost about $0.001 to $0.002, and one with three rounds about
$0.006. The agents need about 6 to 21 s per question, and up to 23 s with three rounds. From the command
line it can take about 30 s, because the program and the search models load every time.

### Ask them from another agent (A2A)

A2A (Agent2Agent) is a protocol for agents that talk to each other over HTTP. With MCP, a model uses our
app as a tool. With A2A, another agent gives ours a whole task and gets the result back.

Start the server in one terminal and wait until it says that it is ready:

```bash
python a2a_server.py
```

Ask a question in a second terminal:

```bash
python a2a_client.py "Who won in Monaco in 2024?"
```

- **Agent Card:** the server describes itself at `http://127.0.0.1:9999/.well-known/agent-card.json`: its
  name, its skill and where to send questions. The client reads this first.
- **The client** stands in for another agent. It doesn't import our agents, so everything it gets comes
  over the protocol.
- **Result of a task:** an answer, a refusal and "not enough data" are all `COMPLETED`. An empty question
  or one over 2,000 characters is `REJECTED` before any LLM call. A real problem, such as no credit, is
  `FAILED` with a short message.
- **No memory:** every question is separate.
- **One question at a time:** a second one waits for the first. There is no streaming, and a running
  question can't be cancelled.

> ⚠️ **Don't open this server to the internet.** It has no login, and every question spends your API
> credit. It listens only on `127.0.0.1`, so only programs on your own computer can reach it.

### Test the app with a skill

[`test-f1-app`](.claude/skills/test-f1-app/SKILL.md) is an Agent Skill: a file with instructions that
Claude Code reads when it needs them. It runs up to 4 questions through the agents, compares the answers
with facts that were checked before, and reports pass or fail. It doesn't change any files.

Open a new Claude Code session in the project's main folder and type:

```
/test-f1-app
```

You can also add your own question after the name. All 4 questions cost about $0.01 or less.

| What was tested | Result |
|---|---|
| The skill's 4 questions, run by hand with the command from the file | ✅ 4 of 4 as expected |
| A wrong expected fact (Norris as the Monaco 2024 winner) | ✅ reported as a fail |
| A question about the code | ✅ the skill was not used |

### How this covers Homework 5

| Point | Where |
|---|---|
| Grounding agent: F1 or not, polite refusal | `grounding()` in `agents.py` |
| Search agent: finds documents by embeddings | `search()` in `agents.py`, which uses the search from `ask.py` |
| REST API agent | `rest_api()` in `agents.py`, requests in `f1_api.py` |
| Validation agent: does the answer fit the question? | `validation()` in `agents.py` |
| If not, search again with a rewritten question, 3 rounds at most | `after_validation()` and `MAX_ROUNDS` in `agents.py` |
| No good answer: say so and ask the user to rephrase | the end of `validation()` |
| LangGraph | `build_graph()` in `agents.py` |
| A2A | `a2a_server.py` and `a2a_client.py` |
| Agent Skill | `.claude/skills/test-f1-app/SKILL.md` |

### Tests and known limits

I tested the agents with 8 real questions and compared each answer with its sources. In the last run of
each, I found no wrong facts.

| Question | Result | Rounds |
|---|---|---|
| Who won in Monaco in 2024? | ✅ Leclerc | 1 |
| Which tyres did Hamilton use in Singapore in 2025? | ✅ Medium, Hard, Soft, from OpenF1; our document wrongly says Medium, Hard | 1 |
| Who was the champion in 2021? | ✅ Verstappen | 1 |
| Lando top man? | ✅ 1st in 2025, 4th in 2026. An earlier run called a race late in the season "Mid-2025" | 1 |
| Почему Пиастри потерял место в Сингапуре в 2025 году? | ✅ Norris passed him at Turn 3 | 1 |
| Which tyres are used in long wet races? | ✅ "not enough data", which is true | 3 |
| Какие шины используют в долгих дождевых гонках? | ✅ the same, in Russian | 3 |
| How do I bake bread? | ✅ polite refusal | 0 |

- **The checker is an LLM too, so it can miss mistakes.** It accepted "Mid-2025", and once a
  quote that was cut so that its meaning changed. The prompts now forbid such quotes, but it can happen again.
- **Questions we can't answer are the slowest and most expensive,** because all 3 rounds run.
- **Our data is synthetic.** If the websites have no fact to compare, a mistake in our documents can still
  end up in the answer.
- **The full evaluation was not run on the agents.** The [evaluation results](#evaluation) below are for
  `ask.py`. 8 questions are few.
- **A2A was tested only with `a2a_client.py`,** which uses the same SDK as the server.

---

## Evaluation

### Golden set

[`evals/golden_set.jsonl`](evals/golden_set.jsonl) has 20 questions. Each has an expected answer, key
facts, optional facts and the documents needed to answer it.

- **Types:** 7 easy, 5 explanation, 3 comparison, 2 vague, 3 with no answer in the data.
- **Languages:** 10 Russian, 9 English, 1 mixed.
- **Who wrote it:** the questions were drafted with Claude. I wrote the answers from the documents, and
  they were then checked against the data and corrected where needed.

### What is measured

The retriever (finds the documents) and the generator (writes the answer) are scored separately, so a
bad answer shows which part to fix.

| Score | Part | What it tells |
|---|---|---|
| Needed documents (free) | Retriever | Did the generator get the documents it needs? |
| RAGAS context recall, 0 to 1 | Retriever | How much of the expected answer is in the documents found? |
| RAGAS context precision, 0 to 1 | Retriever | Are the useful documents placed above the useless ones? |
| RAGAS faithfulness, 0 to 1 | Generator | Is everything in the answer supported by the documents? |
| "Not found" check (free) | Whole app | Did the app say "not found" although the data has the answer? |
| LLM judge, 1 to 5 | Whole app | Does the answer have all the key facts, and is anything wrong? |

**The judge** compares the answer with the key facts:

| Score | Meaning |
|---|---|
| 5 | All key facts are there and nothing is wrong. For a question with no answer in the data: an honest "not found" |
| 4 | Correct, but a small detail of a key fact is missing |
| 3 | Correct, but a whole key fact is missing |
| 2 | The main idea is right, but a fact is wrong. Or an honest "not found", although the data has the answer |
| 1 | The main answer is wrong or invented |

It is Claude Sonnet, a stronger model than the generator (Claude Haiku), so the generator doesn't grade
its own work. Before using it, I tested it on 10 hand-written answers: it gave the expected score to
9 of the 9 that had one.

### Where RAGAS ran

RAGAS was about 90% of the cost when it ran on every question. So by default it runs only on answers
that look wrong: the judge gave less than 5, a needed document was missed, or the app said "not found"
although the data has the answer.

**There was no RAGAS run on all 20 questions, to save cost.** 7 questions have RAGAS scores:

| Question | Run | Recall | Precision | Faithfulness | Judge |
|---|---|---|---|---|---|
| Air temperature, Monaco 2024 | first run | 1.0 | 1.0 | 1.0 | 5 |
| Verstappen's pit stop, Miami 2023 | first run | 1.0 | 1.0 | 1.0 | 5 |
| Hamilton's lost place, Singapore 2025 | first run, 3 times | 1.0, 1.0, 0.4 | 1.0, 1.0, 1.0 | 1.0, 1.0, 1.0 | 5, 5, 3 |
| Hamilton's first Ferrari season | first run | 1.0 | 1.0 | 1.0 | 5 |
| Points increase, Verstappen or Norris | first run | 1.0 | 1.0 | 1.0 | 5 |
| Piastri's lost place, Singapore 2025 | 20 questions, before the fix | 1.0 | 1.0 | 1.0 | 3 |
| Shorter Singapore lap | 20 questions, after the fix | 1.0 | 0.7 | n/a | 5 |

For 3 of the other 13 questions, the data has no answer and the app honestly said so, so RAGAS has
nothing to score. The remaining 10 were not scored with RAGAS.

---

## Test results

### Homework 3: evaluation

| Run on all 20 questions | Judge gave 5 | Needed documents found | Honest "not found" |
|---|---|---|---|
| [Before the fix](results/hw3-20-questions.md) | 19 of 20 | 17 of 17 | 3 of 3 |
| [After the fix](results/hw3-after-fix.md) | 20 of 20 | 17 of 17 | 3 of 3 |

**The extra point is chance, not the fix:** the fix didn't change any filter in the second run. The real
evidence is the test below.

**What the evaluation found, and the fix:** to explain how a driver lost a place, the app needs the
incidents document, but Haiku sometimes put only race reports in the filter. The generator then gave a
partial answer and said it had found it, so there was no second try. Now `ask.py` always searches race
reports and incidents together. I asked for the filter 10 times per question and applied the rule to the
same outputs:

| Question | Incidents hidden without the rule | With the rule |
|---|---|---|
| Piastri's lost place | 8 of 10 | 0 of 10 |
| Hamilton's lost place | 0 of 10 (but it happened in 1 of 3 earlier runs) | 0 of 10 |

**Why RAGAS alone is not enough:** asked how Piastri lost a place, the app once left out the light
contact with Norris. RAGAS gave 1.0 for recall, precision and faithfulness: the right documents were
found and nothing was invented. Only the judge noticed that a fact was missing, and gave 3.

**Known limits:**
- **The generator can leave out a fact it has read.** Five runs of the Piastri question after the fix got
  5, 3, 5, 5 and 3. The Hamilton question got 5 in all five.
- **The judge can be too generous.** For the shorter Singapore lap, the app says the documents don't give
  the reason, although its own answer contains it. The judge still gave 5. The "not found" check was
  added because of this, and it flagged the answer in the next run.
- **Scores vary between runs.** Most questions ran only once before and once after the fix.
- **20 questions are few,** and they come from the same synthetic data that the app searches, so they
  say little about real questions on real data.

### Homework 2: filter, reranker and second try

Full results are in [`results/`](results/).

| Question | Before | After |
|---|---|---|
| Какая техническая команда лидировала в 2024 году в общем зачете на этапе гран-при Монако? | right document 5th | 1st |
| What was the pole position time at the 2024 Monaco Grand Prix? | right document 4th | 1st |
| Кто выиграл чемпионат пилотов Формулы 1 в 2023 году? | ❌ failed | ✅ correct in 5 of 5 runs |
| Кто был лучшим в сезоне 23 года? | ❌ failed | ✅ correct in 5 of 5 runs |
| Second test set, 20 questions: right document in 1st place | 15 of 20 | 20 of 20 |

In the last test, all 44 runs of `ask.py` ended as expected: 38 correct answers, and 6 times
"not found" for questions the data can't answer.

**What fixed what:**
- **The filter** moved both Monaco documents and the whole second set to 1st place. But for the
  Singapore corner question, Haiku sometimes picks the wrong document type, which hides the right
  document.
- **The second try** fixed that, because it searches without the filter.
- **The reranker alone did not fix the 2023 champion.** It puts Max Verstappen's profile only 6th or
  7th, behind other drivers' profiles with almost the same wording. Giving Haiku 40 documents on the
  second try fixed it.
- **The number 40 was chosen after seeing where the two failed questions rank** (7th and 38th). As a
  check, 6 new questions of the same kind were all answered correctly (18 of 18 runs), but only 2 of
  them needed the second try.

**Known limits:**
- **Slow:** about 20 s per question, and 27 s with a second try, on a Mac with 8 GB of memory. Part of
  this is loading the models on every run. The [MCP server](#mcp-server) loads them only once.
- **Off-topic questions always use both tries**, because the first one never finds an answer.
- **"Кто был лучшим в сезоне 23 года?" only just fits:** its document is 38th of the 40.
- **Side remarks can be wrong:** asked about the 2022 Monaco winner, it correctly said the answer
  isn't there, but also claimed that the documents cover Monaco 2023, which they don't.
- **Answers and filters vary between runs**, even for the same question.
- **Source links point to the `hw1` branch**, where the dataset is the same.

### Homework 1: basic search

Results from the first version of `ask.py`, before the filter and reranker. "Place" is the position
of the right document among the 5 retrieved.

| Question | Place in top 5 | Answer |
|---|---|---|
| Какой тип резины автомобиля использовал Макс Ферстапен в 2023 году на гран-при в Майами? | 1st: `2023-miami-tyre-strategy-max-verstappen` | ✅ Correct: Hard, then Medium |
| Какая техническая команда лидировала в 2024 году в общем зачете на этапе гран-при Монако? | 5th: `2024-monaco-standings` | ✅ Correct: Red Bull Racing, 276 points |
| На каком повороте теряют максимальное количество времени гонщики формулы 1 на гран-при Сингапура в 2025 году? | 1st: `2025-singapore-performance-analysis` | ✅ Correct: Turn 14 |
| Where Antonelli was born? | 1st: `2025-driver-profile-andrea-kimi-antonelli` | ✅ Correct: Bologna, Italy |
| Кто выиграл чемпионат пилотов Формулы 1 в 2023 году? | Not in the top 5 (expected `2023-driver-profile-max-verstappen`) | ❌ Failed: said the documents don't contain the answer |
| What's the capital of France? | Off-topic, no right document | ✅ Correctly declined to answer |

The 2023 champion question is a retrieval failure, not an LLM failure: the dataset has the answer,
but the search didn't find that document, so the LLM never saw it and said so instead of guessing.
Homework 2 fixed this.

---

## Project structure

```
f1-rag/
├── data/
│   └── f1_docs.jsonl          # synthetic F1 documents (generated)
├── index.py                   # embeds the documents → FAISS index in index/
├── ask.py                     # question → filter → search → reranker → answer with sources
├── mcp_server.py              # MCP server with the tools ask_f1 and search_f1
├── agents.py                  # the four agents and their route (LangGraph)
├── f1_api.py                  # gets facts from the Jolpica-F1 and OpenF1 websites
├── a2a_server.py              # lets other agents ask our agents over A2A
├── a2a_client.py              # a small example of such another agent
├── .mcp.json                  # tells Claude Code how to start the server
├── .claude/
│   ├── settings.json          # blocks Claude Code's web tools in this project
│   └── skills/test-f1-app/
│       └── SKILL.md           # a skill for Claude Code that tests the app
├── requirements.txt           # Python dependencies
├── requirements-evals.txt     # extra packages for evals/
├── scripts/
│   ├── facts_drivers.py       # driver bios + season results
│   ├── facts_teams.py         # teams, cars, regulations
│   ├── facts_circuits.py      # circuits + every corner
│   ├── facts_races.py         # the 3 Phase A races
│   ├── build_dataset.py       # renders facts → f1_docs.jsonl
│   ├── validate_dataset.py    # schema + naming + length + coverage checks
│   ├── check_retrieval.py     # where the right documents rank (makes paid Haiku calls)
│   └── check_mcp.py           # tests the MCP server (free)
├── evals/
│   ├── golden_set.jsonl       # 20 questions with expected answers and needed documents
│   ├── run_evals.py           # runs the app on the golden set and scores it (paid)
│   ├── judge.py               # the LLM judge: prompt, scale and call
│   ├── test_judge.py          # tests the judge on hand-written answers (paid)
│   └── costs.py               # counts the cost and stops at the limit
├── results/                   # saved test results for Homework 2 and 3
├── index/                     # generated by index.py, not in git
├── .env                       # your API key, not in git
└── README.md
```
