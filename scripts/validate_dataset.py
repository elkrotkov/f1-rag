"""Validate data/f1_docs.jsonl (standard library only).

Run:  python scripts/validate_dataset.py
Exits with code 1 if any check fails.
"""
import json
import sys
from collections import Counter
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "f1_docs.jsonl"

DOC_TYPES = {
    "driver_profile", "team_profile", "car_spec", "regulations", "circuit", "circuit_corner",
    "race_report", "performance_analysis", "weather", "tyre_strategy", "pit_stops",
    "qualifying", "incidents", "standings",
}

# field -> allowed types
FIELDS = {
    "doc_type": (str,), "season": (int, type(None)), "seasons": (list,), "round": (int, type(None)),
    "grand_prix": (str, type(None)), "circuit": (str, type(None)), "country": (str, type(None)),
    "drivers": (list,), "teams": (list,), "source": (str,),
}

DRIVERS = {
    "Max Verstappen", "Sergio Pérez", "Lewis Hamilton", "George Russell", "Charles Leclerc", "Carlos Sainz",
    "Lando Norris", "Oscar Piastri", "Fernando Alonso", "Lance Stroll", "Esteban Ocon", "Pierre Gasly",
    "Alexander Albon", "Logan Sargeant", "Yuki Tsunoda", "Nyck de Vries", "Valtteri Bottas", "Zhou Guanyu",
    "Kevin Magnussen", "Nico Hülkenberg", "Daniel Ricciardo", "Andrea Kimi Antonelli", "Isack Hadjar",
    "Liam Lawson", "Gabriel Bortoleto", "Oliver Bearman", "Franco Colapinto",
}

COMMON_TEAMS = {"Red Bull Racing", "Mercedes", "Ferrari", "McLaren", "Aston Martin", "Alpine", "Williams", "Haas"}
TEAMS_BY_SEASON = {
    2023: COMMON_TEAMS | {"AlphaTauri", "Alfa Romeo"},
    2024: COMMON_TEAMS | {"RB", "Kick Sauber"},
    2025: COMMON_TEAMS | {"Racing Bulls", "Kick Sauber"},
}
ALL_TEAMS = set().union(*TEAMS_BY_SEASON.values())

SHORT_TYPES = {"tyre_strategy": (60, 150), "circuit_corner": (60, 150)}
DEFAULT_WORDS = (100, 300)


def check_doc(d, errors, lineno):
    for key in ("id", "text", "metadata"):
        if key not in d:
            errors.append(f"line {lineno}: missing '{key}'")
            return
    md = d["metadata"]
    for field, types in FIELDS.items():
        if field not in md:
            errors.append(f"line {lineno} ({d['id']}): missing metadata.{field}")
        elif not isinstance(md[field], types) or isinstance(md[field], bool):
            errors.append(f"line {lineno} ({d['id']}): metadata.{field} has type {type(md[field]).__name__}")
    extra = set(md) - set(FIELDS)
    if extra:
        errors.append(f"line {lineno} ({d['id']}): unexpected metadata fields {sorted(extra)}")
    if md.get("doc_type") not in DOC_TYPES:
        errors.append(f"line {lineno} ({d['id']}): unknown doc_type {md.get('doc_type')!r}")
    if md.get("source") != "synthetic":
        errors.append(f"line {lineno} ({d['id']}): source must be 'synthetic'")
    if not all(isinstance(s, int) for s in md.get("seasons", [])) or not md.get("seasons"):
        errors.append(f"line {lineno} ({d['id']}): seasons must be a non-empty list of integers")
    if md.get("season") is not None and md["season"] not in md.get("seasons", []):
        errors.append(f"line {lineno} ({d['id']}): season {md['season']} not in seasons")

    # naming rules
    for name in md.get("drivers", []):
        if name not in DRIVERS:
            errors.append(f"line {lineno} ({d['id']}): unknown driver spelling {name!r}")
    allowed = TEAMS_BY_SEASON.get(md.get("season"), ALL_TEAMS)
    for team in md.get("teams", []):
        if team not in allowed:
            errors.append(f"line {lineno} ({d['id']}): team {team!r} not valid for season {md.get('season')}")

    # length
    lo, hi = SHORT_TYPES.get(md.get("doc_type"), DEFAULT_WORDS)
    words = len(d["text"].split())
    if not lo <= words <= hi:
        errors.append(f"line {lineno} ({d['id']}): {words} words, expected {lo}-{hi}")


def show(title, docs):
    print(f"\n{title}")
    if not docs:
        print("  ❌ no matching documents")
    for d in docs:
        print(f"  - {d['id']}: {d['text'][:200]}...")
    return bool(docs)


def main():
    errors, docs, ids = [], [], Counter()
    for lineno, line in enumerate(PATH.read_text(encoding="utf-8").splitlines(), 1):
        try:
            d = json.loads(line)
        except json.JSONDecodeError as e:
            errors.append(f"line {lineno}: invalid JSON ({e})")
            continue
        check_doc(d, errors, lineno)
        if "id" in d:
            ids[d["id"]] += 1
        docs.append(d)
    errors += [f"duplicate id {i!r} ({n} times)" for i, n in ids.items() if n > 1]

    print(f"Documents: {len(docs)}")
    print("\nBy doc_type:")
    for k, v in sorted(Counter(d["metadata"]["doc_type"] for d in docs).items()):
        print(f"  {k:<22} {v}")
    print("\nBy grand_prix:")
    for k, v in sorted(Counter(str(d["metadata"]["grand_prix"]) for d in docs).items()):
        print(f"  {k:<22} {v}")

    def where(**f):
        out = []
        for d in docs:
            md = d["metadata"]
            if all((v(md[k]) if callable(v) else md[k] == v) for k, v in f.items()):
                out.append(d)
        return out

    coverage = [
        show("Q1: What tyre compound did Max Verstappen use at the 2023 Miami GP?",
             where(doc_type="tyre_strategy", season=2023, grand_prix="Miami",
                   drivers=lambda x: "Max Verstappen" in x)),
        show("Q2: Which team was leading the overall standings in 2024 at the Monaco GP?",
             where(doc_type="standings", season=2024, grand_prix="Monaco")),
        show("Q3: At which corner do F1 drivers lose the most time at the 2025 Singapore GP?",
             where(doc_type="performance_analysis", grand_prix="Singapore", seasons=lambda s: 2025 in s)),
    ]
    if not all(coverage):
        errors.append("at least one test question has no matching documents")

    if errors:
        print(f"\n❌ {len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print("\n✅ All checks passed.")


if __name__ == "__main__":
    main()
