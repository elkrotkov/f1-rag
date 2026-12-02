# f1-rag

A question-answering assistant for **Formula 1 (2020–2026)**, built step by step to learn modern
AI engineering: RAG, retrieval optimization, evaluation, MCP and multi-agent systems.

Example questions it should answer:
- What tyre compound did Max Verstappen use at the 2023 Miami GP?
- Which team was leading the constructors' standings at the 2024 Monaco GP?
- At which corner do drivers lose the most time at the 2025 Singapore GP?

> **Status:** early stage. Building the Phase A dataset (Homework 1). Sections marked *(planned)*
> describe where the project is going, not what exists today.

---

## Roadmap

Each stage lives on its own branch.

| Stage | Branch | What it adds | Status |
|---|---|---|---|
| 1. Basic RAG | `hw1` | Synthetic F1 dataset → embeddings → FAISS → LLM answer | 🚧 in progress |
| 2. Better retrieval | `hw2-rerank-metadata` | Metadata filtering + reranker | ⏳ planned |
| 3. Evaluation | `hw3-evals` | Golden set, RAGAS metrics, LLM-as-a-Judge | ⏳ planned |
| 4. MCP server | `hw4-mcp-server` | Exposes the assistant as an MCP server | ⏳ planned |
| 5. Multi-agent | `hw5-agents` | Grounding → Search → REST API → Validation agents, A2A endpoint | ⏳ planned |

---

## How it works *(planned for stage 1)*

```
                ┌──────────── indexing (once) ────────────┐
data/f1_docs.jsonl → embed each doc (bge-small) → FAISS index
                └─────────────────────────────────────────┘

question → embed → FAISS top-k search → relevant docs + question → LLM → answer
```

## Tech stack

| Part | Choice |
|---|---|
| Language | Python 3.13 |
| Environment | [uv](https://docs.astral.sh/uv/) |
| Embeddings | `BAAI/bge-small-en-v1.5` via sentence-transformers (free, runs locally) |
| Vector store | FAISS (local) |
| LLM for answers | *to be decided* |

---

## Dataset

`data/f1_docs.jsonl`: one document per line:

```json
{"id": "2023-miami-tyre-strategy-max-verstappen",
 "text": "At the 2023 Miami Grand Prix, Max Verstappen ...",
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
> Jolpica-F1 and OpenF1 APIs is added in stage 5.

---

## Getting started

```bash
git clone https://github.com/elkrotkov/f1-rag.git
cd f1-rag
uv venv --python 3.13
source .venv/bin/activate
```

Validate the dataset *(once generated)*:

```bash
python scripts/validate_dataset.py
```

*(Indexing and question-answering commands will be added as stage 1 is built.)*

## Project structure

```
f1-rag/
├── data/
│   └── f1_docs.jsonl          # synthetic F1 documents
├── scripts/
│   └── validate_dataset.py    # schema + naming + coverage checks
└── README.md
```
