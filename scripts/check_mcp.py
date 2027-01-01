"""Check the MCP server the way a host uses it: start it and talk to it over stdio. Free, no API calls.

Run:  python scripts/check_mcp.py
"""

import asyncio
import json
import sys
import time
from pathlib import Path

from mcp import Client, StdioServerParameters, stdio_client

ROOT = Path(__file__).resolve().parent.parent
# The server gets no API key from us: the client passes on only a few variables, such as PATH.
SERVER = StdioServerParameters(command=sys.executable, args=[str(ROOT / "mcp_server.py")])


def check(name, ok, detail=""):
    print(f"{'OK  ' if ok else 'FAIL'} {name}{': ' + detail if detail else ''}")
    FAILED.extend([] if ok else [name])


FAILED = []


async def search(client, **arguments):
    """Call search_f1. Returns the result (None after an error), the error text and the seconds."""
    start = time.time()
    result = await client.call_tool("search_f1", arguments)
    text = result.content[0].text
    return (None, text, time.time() - start) if result.is_error else (json.loads(text), "", time.time() - start)


def ids(result):
    return [d["id"] for d in result["documents"]] if result else []


async def main():
    with open(ROOT / "index" / "mcp_check.log", "w") as log:  # index/ is not in git
        start = time.time()
        async with Client(stdio_client(SERVER, errlog=log)) as client:
            tools = (await client.list_tools()).tools
            check("server starts in under 30 s", time.time() - start < 30, f"{time.time() - start:.1f} s")
            check("two read-only tools", [t.name for t in tools] == ["ask_f1", "search_f1"]
                  and all(t.annotations.read_only_hint for t in tools))
            if "--schemas" in sys.argv:
                for t in tools:
                    print(json.dumps(t.model_dump(exclude_none=True, by_alias=True), ensure_ascii=False, indent=1))

            r, error, seconds = await search(client, query="Who won the 2023 Miami Grand Prix?")
            check("plain query", "2023-miami-race-report" in ids(r), f"{seconds:.1f} s (first call) {ids(r)[:2]} {error}")
            r, error, seconds = await search(client, query="Какие шины?", season=2024, grand_prix="Monaco",
                                             driver="Max Verstappen", limit=1)
            check("all filters, in Russian", ids(r) == ["2024-monaco-tyre-strategy-max-verstappen"], f"{seconds:.1f} s {error}")
            r, error, _ = await search(client, query="tyres", driver="Perez")
            check('"Perez" finds Sergio Pérez', bool(r) and "Sergio Pérez" in r["filter"], error or r["filter"])
            r, error, _ = await search(client, query="How long is the lap?", season=2025, grand_prix="Singapore")
            check("a season keeps circuit documents", "circuit-singapore" in ids(r), error)
            r, error, _ = await search(client, query="points", season=2021, driver="Lando Norris")
            check("a filter that fits nothing says so", bool(r) and len(r["notes"]) == 1 and len(ids(r)) == 5, error or str(r["notes"]))
            r, error, _ = await search(client, query="points", limit=20)
            check("limit 20", len(ids(r)) == 20, error)

            _, error, _ = await search(client, query="pole", grand_prix="Monza")
            check("unknown race lists the allowed ones", "Miami, Monaco, Singapore" in error, error)
            _, error, _ = await search(client, query="pole", season=1999)
            check("unknown season lists the allowed ones", "2023, 2024, 2025" in error, error)
            _, error, _ = await search(client, query="pole", limit=100)
            check("wrong limit", bool(error), error.replace("\n", " "))
            _, error, _ = await search(client, query=" ")
            check("empty query", "empty" in error, error)
            empty = await client.call_tool("ask_f1", {"question": " "})
            check("empty question", empty.is_error, empty.content[0].text)
            r, error, seconds = await search(client, query="Who won in Monaco?")
            check("still works after the errors", len(ids(r)) == 5, f"{seconds:.1f} s {error}")

            both = await asyncio.gather(
                search(client, query="weather", season=2023, grand_prix="Miami", limit=1),
                search(client, query="weather", season=2025, grand_prix="Singapore", limit=1),
            )
            check("two calls at once", [ids(r) for r, _, _ in both] == [["2023-miami-weather"], ["2025-singapore-weather"]])

        # A new server, and the two calls come before the models are loaded.
        async with Client(stdio_client(SERVER, errlog=log)) as client:
            both = await asyncio.gather(search(client, query="weather"), search(client, query="pole position"))
            check("two first calls at once", all(len(ids(r)) == 5 for r, _, _ in both), f"{max(s for *_, s in both):.1f} s")

    sys.exit(f"{len(FAILED)} checks failed" if FAILED else None)


if __name__ == "__main__":
    asyncio.run(main())
