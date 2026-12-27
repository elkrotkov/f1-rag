"""Measure search quality only: where does the expected document land?

Costs one small Haiku call per question (to extract the filters). No answers are generated.

Run:  python scripts/check_retrieval.py > results/some-name.md
"""

import subprocess
import sys
from datetime import date
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import ask  # noqa: E402  (our ask.py: we test its real retrieve())

ask.TOP_K = 264  # rank every document, not only the top 5
ask.SentenceTransformer = lru_cache(ask.SentenceTransformer)  # load the model only once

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


def check(title, questions):
    """Print one table, the totals, and the top 5 ids for each question."""
    ranks, details = [], []
    print(f"\n## {title}\n\n| # | Question | Expected document | Filter | Rank | Top 5 | Top 20 |\n|---|---|---|---|---|---|---|")
    for n, (question, expected) in enumerate(questions, 1):
        filters = ask.extract_filters(question)
        docs, fell_back = ask.retrieve(question, filters)
        ids = [doc["id"] for doc in docs]
        rank = ids.index(expected) + 1 if expected in ids else None  # None = the filter removed it
        ranks.append(rank or 999)
        shown = ask.describe(filters) + (" (nothing fits: searched all)" if fell_back else f" ({len(ids)} documents)")
        details.append(f"{n}. {question}\n" + "\n".join(f"   - `{i}`" for i in ids[:5]))
        print(f"| {n} | {question} | `{expected}` | {shown} | {rank or 'FILTERED OUT'} "
              f"| {'yes' if ranks[-1] <= 5 else 'NO'} | {'yes' if ranks[-1] <= 20 else 'NO'} |")
    total = len(ranks)
    print(f"\n**Totals:** 1st {ranks.count(1)}/{total}, top 5 {sum(r <= 5 for r in ranks)}/{total}, "
          f"top 20 {sum(r <= 20 for r in ranks)}/{total}, filtered out {ranks.count(999)}/{total}")
    print("\nTop 5 found:\n\n" + "\n".join(details))


# "-dirty" after the commit hash means tracked files had uncommitted changes.
commit = subprocess.check_output(["git", "describe", "--always", "--dirty"], cwd=ROOT, text=True).strip()
print(f"# Retrieval check\n\n- Date: {date.today()}\n- Commit: {commit}\n- Embedding model: `{ask.EMBED_MODEL}`")
check("Main set", MAIN)
check("Second set (10 English, then 10 Russian)", SECOND)
