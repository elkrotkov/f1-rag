# f1-rag

A question-answering assistant for **Formula 1** (three races and the 2023–2025 seasons so far;
the goal is 2020–2026), built step by step to learn modern AI engineering: RAG, retrieval
optimization, evaluation, MCP and multi-agent systems.

Example questions it should answer:
- What tyre compound did Max Verstappen use at the 2023 Miami GP?
- Which team was leading the constructors' standings at the 2024 Monaco GP?
- At which corner do drivers lose the most time at the 2025 Singapore GP?

> **Status:** stages 1 and 2 (Homework 1 and 2) are done: `ask.py` answers questions from the
> Phase A dataset (264 documents) in the language they are asked in (tested in English and Russian)
> and shows its sources. Stage 2 added a metadata filter, a reranker and a second search. See
> [Test results](#test-results) for what works and what doesn't yet. Items marked
> *planned* describe where the project is going, not what exists today.

---

## Roadmap

Each stage lives on its own branch.

| Stage | Branch | What it adds | Status |
|---|---|---|---|
| 1. Basic RAG | `hw1` | Synthetic F1 dataset → embeddings → FAISS → LLM answer | ✅ done |
| 2. Better retrieval | `hw2-rerank-metadata` | Metadata filtering + reranker | ✅ done |
| 3. Evaluation | `hw3-evals` | Golden set, RAGAS metrics, LLM-as-a-Judge | ⏳ planned |
| 4. MCP server | `hw4-mcp-server` | Exposes the assistant as an MCP server | ⏳ planned |
| 5. Multi-agent | `hw5-agents` | Grounding → Search → REST API → Validation agents, A2A endpoint | ⏳ planned |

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
> `"source": "synthetic"`. Don't use it as a reference for real F1 results. Real data from the
> Jolpica-F1 and OpenF1 APIs will be added in stage 5.

---

## Getting started

You need [uv](https://docs.astral.sh/uv/) and an Anthropic API key with some credit.

**1. Install**

```bash
git clone -b hw2-rerank-metadata https://github.com/elkrotkov/f1-rag.git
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

---

## Test results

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
  this is loading the models on every run.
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
├── requirements.txt           # Python dependencies
├── scripts/
│   ├── facts_drivers.py       # driver bios + season results
│   ├── facts_teams.py         # teams, cars, regulations
│   ├── facts_circuits.py      # circuits + every corner
│   ├── facts_races.py         # the 3 Phase A races
│   ├── build_dataset.py       # renders facts → f1_docs.jsonl
│   ├── validate_dataset.py    # schema + naming + length + coverage checks
│   └── check_retrieval.py     # where the right documents rank (makes paid Haiku calls)
├── results/                   # saved test results for Homework 2
├── index/                     # generated by index.py, not in git
├── .env                       # your API key, not in git
└── README.md
```
