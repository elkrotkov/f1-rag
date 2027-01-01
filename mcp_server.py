"""MCP server: lets a host, such as Claude Code, use this app through two tools.

ask_f1     asks our whole app and returns a finished answer with sources (paid: Haiku calls)
search_f1  only searches and returns the documents, so the host writes the answer (free)

The host starts this file itself (see .mcp.json) and talks to it through stdin and stdout.
So never print() here: stdout belongs to the protocol. Log messages go to stderr.
"""

import json
import os
import threading
import unicodedata
from pathlib import Path
from typing import Annotated, TypedDict

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import Field

ROOT = Path(__file__).resolve().parent

# --- Descriptions: the host's model reads them to decide which tool to call, and when ---
# Each one says when to use the tool, when to use the other one, what the data covers, what comes back.
ASK_DESCRIPTION = """Answer one factual question about Formula 1 from this project's documents.

Use it for a single question with a clear answer: who, what, when, why, how many.
To compare things, explore a topic or see the documents themselves, use search_f1.

Use it even if you think you know the answer: the data is synthetic and may differ from real life.
It covers three races (Miami 2023, Monaco 2024, Singapore 2025), their circuits, and the drivers,
teams, cars, rules and results of the 2023-2025 seasons.

Returns a finished answer with quotes and sources. Keep the sources when you pass it on.
Answer only from what it returns: no web search, no facts from memory, even if you remember it differently.
If "found" is false, try search_f1. If that has no answer either, say so."""

SEARCH_DESCRIPTION = """Find Formula 1 documents in this project and return their full text, without an answer.

Use it to compare drivers, teams or races, to explore a topic, to see which documents exist,
or when ask_f1 found nothing. For one factual question, use ask_f1.

Use it even if you think you know the answer: the data is synthetic and may differ from real life.
It covers three races (Miami 2023, Monaco 2024, Singapore 2025), their circuits, and the drivers,
teams, cars, rules and results of the 2023-2025 seasons.

Set season, grand_prix or driver when the question names one. To compare two drivers, search for each.
Answer only from the returned documents and name their ids: no web search, no facts from memory,
even if you remember it differently. If they don't contain the answer, say so."""

# The host shows this to its model at the start of every session, before any tool is chosen.
INSTRUCTIONS = """For Formula 1 questions, answer only from this server's tools, never from the web or memory, \
and if they have no answer, say so."""


# --- What the filters accept: the values that really occur in our documents ---
def allowed_values(field):
    with (ROOT / "data" / "f1_docs.jsonl").open(encoding="utf-8") as f:
        values = [json.loads(line)["metadata"][field] for line in f]
    flat = {v for value in values for v in (value if isinstance(value, list) else [value])}
    return sorted(flat - {None})


SEASONS, RACES, DRIVERS = (allowed_values(field) for field in ("seasons", "grand_prix", "drivers"))


def listed(values):
    return ", ".join(map(str, values))


def words(name):
    """The words of a name in small letters without accents: "Sergio Pérez" -> {"sergio", "perez"}."""
    plain = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode()
    return set(plain.lower().split())


def find_name(name, allowed, what):
    """The allowed name that contains all the given words, so "Perez" finds "Sergio Pérez"."""
    wanted = words(name) - {"grand", "prix", "gp"}  # so "Miami Grand Prix" finds "Miami"
    found = [a for a in allowed if wanted and wanted <= words(a)]
    if len(found) != 1:
        raise ToolError(f"Unknown {what}: {name!r}. Use one of: {listed(allowed)}.")
    return found[0]


# --- The app ---
# One call at a time: the models use a lot of memory, and two calls must not load them twice.
LOCK = threading.Lock()


def load_app():
    """Import ask.py on the first call, not when the server starts.

    The import takes about 10 seconds and the models up to 1 GB of memory. Claude Code starts this
    server in every session, waits at most 30 seconds, and often never asks about Formula 1.
    After the first call everything stays loaded.
    """
    if not (ROOT / "index" / "f1.faiss").exists():
        raise ToolError("The search index is missing. Run: python index.py")
    import ask

    return ask


def link(ask, doc):
    return ask.DOC_URL.format(line=doc["line"])


# --- What the tools return ---
class Source(TypedDict):
    id: str
    url: str


class Answer(TypedDict):
    answer: str
    found: bool
    sources: list[Source]
    filter: str
    second_try: bool
    notes: list[str]


class Document(TypedDict):
    id: str
    text: str
    url: str
    score: float


class SearchResult(TypedDict):
    documents: list[Document]
    filter: str
    notes: list[str]


# --- The server and its tools ---
mcp = MCPServer("f1-rag", instructions=INSTRUCTIONS)
READ_ONLY = ToolAnnotations(read_only_hint=True, open_world_hint=False)


@mcp.tool(description=ASK_DESCRIPTION, annotations=READ_ONLY)
def ask_f1(question: Annotated[str, Field(description="A full question, in any language.")]) -> Answer:
    if not question.strip():
        raise ToolError("The question is empty.")
    with LOCK:
        ask = load_app()
        # The host may pass its own API settings to this process. Use only the key in our .env.
        for name in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN", "ANTHROPIC_BASE_URL"):
            os.environ.pop(name, None)
        try:
            result = ask.answer_or_exit(question)
        except SystemExit as e:  # sys.exit() would stop the server, so send its message to the host
            raise ToolError(str(e)) from None

    cited = ask.cited_docs(result["answer"], result["docs"])
    notes = []
    if result["fell_back"]:
        notes.append("No document fits the filter, so all documents were searched.")
    if result["found"] and not cited:
        notes.append("This answer names no source, so check it before you rely on it.")
    return {
        "answer": result["answer"],
        "found": result["found"],
        "sources": [{"id": d["id"], "url": link(ask, d)} for d in cited],
        "filter": ask.describe(result["filters"]),
        "second_try": result["widened"],
        "notes": notes,
    }


@mcp.tool(description=SEARCH_DESCRIPTION, annotations=READ_ONLY)
def search_f1(
    query: Annotated[str, Field(description="What to look for, in any language.")],
    season: Annotated[int | None, Field(description=f"One of: {listed(SEASONS)}.")] = None,
    grand_prix: Annotated[str | None, Field(description=f"One of: {listed(RACES)}.")] = None,
    driver: Annotated[str | None, Field(description=f"One of: {listed(DRIVERS)}.")] = None,
    limit: Annotated[int, Field(ge=1, le=20, description="How many documents to return.")] = 5,
) -> SearchResult:
    if not query.strip():
        raise ToolError("The query is empty.")
    if season is not None and season not in SEASONS:
        raise ToolError(f"Unknown season: {season}. Use one of: {listed(SEASONS)}.")
    filters = {
        "seasons": [season] if season is not None else [],
        "grand_prix": [find_name(grand_prix, RACES, "grand_prix")] if grand_prix else [],
        "drivers": [find_name(driver, DRIVERS, "driver")] if driver else [],
    }
    with LOCK:
        ask = load_app()
        docs, fell_back = ask.retrieve(query, filters, top_k=limit)
    return {
        "documents": [
            {"id": d["id"], "text": d["text"], "url": link(ask, d), "score": round(d["rerank"], 2)}
            for d in docs
        ],
        "filter": ask.describe(filters) if any(filters.values()) else "none",
        "notes": ["No document fits the filter, so all documents were searched."] if fell_back else [],
    }


if __name__ == "__main__":
    mcp.run()  # stdio is the default transport
