"""Measure search quality only: where does the expected document land after reranking?

Costs one small Haiku call per question (to extract the filters). No answers are generated.

Run:  python scripts/check_retrieval.py > results/some-name.md
"""

import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import ask  # noqa: E402  (our ask.py: we test its real retrieve())

ask.TOP_K = 264  # show the rank of every reranked document, not only the top 5
METADATA = {doc["id"]: doc["metadata"] for doc in ask.load_docs()}

ask.load_dotenv(ROOT / ".env", override=True)  # the API key

# (question, id of the document that should be found)
MAIN = [
    ("Какой тип резины автомобиля использовал Макс Ферстапен в 2023 году на гран-при в Майами?", "2023-miami-tyre-strategy-max-verstappen"),
    ("Какая техническая команда лидировала в 2024 году в общем зачете на этапе гран-при Монако?", "2024-monaco-standings"),
    ("На каком повороте теряют максимальное количество времени гонщики формулы 1 на гран-при Сингапура в 2025 году?", "2025-singapore-performance-analysis"),
    ("Where Antonelli was born?", "2025-driver-profile-andrea-kimi-antonelli"),
    ("Кто выиграл чемпионат пилотов Формулы 1 в 2023 году?", "2023-driver-profile-max-verstappen"),
    ("Кто был лучшим в сезоне 23 года?", "2023-driver-profile-max-verstappen"),
]
SECOND = [
    ("What tyre compound did Max Verstappen use at the 2023 Miami GP?", "2023-miami-tyre-strategy-max-verstappen"),
    ("Which team was leading the overall standings in 2024 at the Monaco GP?", "2024-monaco-standings"),
    ("At which corner do F1 drivers lose the most time at the 2025 Singapore GP?", "2025-singapore-performance-analysis"),
    ("In which city was Andrea Kimi Antonelli born?", "2025-driver-profile-andrea-kimi-antonelli"),
    ("Who was the team principal of Haas in 2024?", "2024-team-profile-haas"),
    ("What major upgrade did the McLaren car get during the 2024 season?", "2024-car-spec-mclaren"),
    ("How fast do drivers go through the Portier corner in Monaco?", "monaco-turn-08"),
    ("How hot and humid was it at the 2025 Singapore Grand Prix?", "2025-singapore-weather"),
    ("How many pit stops were there in total at the 2023 Miami Grand Prix?", "2023-miami-pit-stops"),
    ("What was the pole position time at the 2024 Monaco Grand Prix?", "2024-monaco-qualifying"),
    ("Какой состав шин использовал Макс Ферстаппен на Гран-при Майами 2023 года?", "2023-miami-tyre-strategy-max-verstappen"),
    ("Какая команда лидировала в общем зачёте 2024 года на момент Гран-при Монако?", "2024-monaco-standings"),
    ("В каком повороте гонщики Формулы-1 теряют больше всего времени на Гран-при Сингапура 2025 года?", "2025-singapore-performance-analysis"),
    ("В каком городе родился Андреа Кими Антонелли?", "2025-driver-profile-andrea-kimi-antonelli"),
    ("Кто был руководителем команды Хаас в 2024 году?", "2024-team-profile-haas"),
    ("Какое крупное обновление получила машина Макларен по ходу сезона 2024 года?", "2024-car-spec-mclaren"),
    ("С какой скоростью гонщики проходят поворот Портье в Монако?", "monaco-turn-08"),
    ("Насколько жарко и влажно было на Гран-при Сингапура 2025 года?", "2025-singapore-weather"),
    ("Сколько всего пит-стопов было на Гран-при Майами 2023 года?", "2023-miami-pit-stops"),
    ("С каким временем был завоёван поул на Гран-при Монако 2024 года?", "2024-monaco-qualifying"),
]


def rank_of(expected, ids):
    return ids.index(expected) + 1 if expected in ids else None


def totals(name, ranks):
    total, found = len(ranks), [r for r in ranks if r]
    print(f"- {name}: 1st {found.count(1)}/{total}, top 5 {sum(r <= 5 for r in found)}/{total}, "
          f"not among the reranked documents {total - len(found)}/{total}")


def check(title, questions):
    """Print the rank after the first try (filter + candidates) and after the wide search (all documents)."""
    first, wide, details = [], [], []
    print(f"\n## {title}\n\n| # | Question | Expected document | Filter | First try | Wide search |\n|---|---|---|---|---|---|")
    for n, (question, expected) in enumerate(questions, 1):
        filters = ask.extract_filters(question)
        docs, fell_back = ask.retrieve(question, filters)
        ids = [doc["id"] for doc in docs]
        all_ids = [doc["id"] for doc in ask.retrieve(question, candidates=ask.WIDE_CANDIDATES)[0]]
        first.append(rank_of(expected, ids))
        wide.append(rank_of(expected, all_ids))
        fits = fell_back or ask.matches(METADATA[expected], filters or {})
        missing = f"not in the first {ask.CANDIDATES}" if fits else "FILTERED OUT"
        shown = ask.describe(filters) + (" (nothing fits: searched all)" if fell_back else "")
        details.append(f"{n}. {question}\n   - First try: " + ", ".join(f"`{i}`" for i in ids[:5])
                       + "\n   - Wide search: " + ", ".join(f"`{i}`" for i in all_ids[:5]))
        print(f"| {n} | {question} | `{expected}` | {shown} | {first[-1] or missing} | {wide[-1]} |")
    print("\n**Totals**\n")
    totals("First try", first)
    totals("Wide search", wide)
    print("\nTop 5:\n\n" + "\n".join(details))


# "-dirty" after the commit hash means tracked files had uncommitted changes.
commit = subprocess.check_output(["git", "describe", "--always", "--dirty"], cwd=ROOT, text=True).strip()
print(f"# Retrieval check\n\n- Date: {date.today()}\n- Commit: {commit}\n- Embedding model: `{ask.EMBED_MODEL}`"
      f"\n- Reranker: `{ask.RERANK_MODEL}`, first try {ask.CANDIDATES} candidates, wide search all documents")
check("Main set", MAIN)
check("Second set (10 English, then 10 Russian)", SECOND)
