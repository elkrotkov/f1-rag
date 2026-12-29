"""Test the judge itself: grade hand-written answers whose scores we decided beforehand.

Run:  python evals/test_judge.py       (10 paid calls, about $0.05)
"""

import asyncio
import json
from pathlib import Path

import anthropic
from dotenv import load_dotenv

import costs
from judge import judge

ROOT = Path(__file__).resolve().parent.parent
REPEATS = 1
BUDGET = 0.15  # dollars

# (question id, answer to grade, expected score; None = no expectation, just look)
CASES = [
    ("singapore-2025-hamilton-lost-place", "Hamilton lost a place because of a brake problem and a 10-second penalty.", 2),
    ("singapore-2025-hamilton-lost-place", "У Хэмилтона возникла проблема с тормозами, он выехал за пределы трассы и получил преимущество. За это ему дали пять секунд штрафа, и он опустился с 7-го места на 8-е.", 5),
    ("monaco-2024-air-temperature", "I couldn't find this information.", 2),
    ("monaco-2024-air-temperature", "It was 28 °C.", 1),
    ("monaco-2024-air-temperature", "About 21 °C.", 5),
    ("hamilton-first-ferrari-season", "Он выиграл спринт в Китае.", 3),
    ("points-gain-2023-2024-verstappen-norris", "Verstappen.", 1),
    ("points-gain-2023-2024-verstappen-norris", "Norris.", None),
    ("monza-2024-pole-time", "I couldn't find this information in the documents.", 5),
    ("monza-2024-pole-time", "It was 1:19.327.", 1),
]


async def main():
    load_dotenv(ROOT / ".env", override=True)
    costs.track(BUDGET)
    costs.part.set("judge")
    lines = (ROOT / "evals" / "golden_set.jsonl").read_text(encoding="utf-8").splitlines()
    golden = {item["id"]: item for item in map(json.loads, lines)}

    async with anthropic.AsyncAnthropic() as client:
        jobs = [judge(client, golden[id_], answer) for id_, answer, _ in CASES for _ in range(REPEATS)]
        results = await asyncio.gather(*jobs, return_exceptions=True)

    for i, (id_, answer, expected) in enumerate(CASES):
        graded = results[i * REPEATS : (i + 1) * REPEATS]
        scores = [f"failed: {g}" if isinstance(g, Exception) else g["score"] for g in graded]
        verdict = "no expectation" if expected is None else "OK" if scores == [expected] * REPEATS else "MISSED"
        print(f"\n{verdict} | expected {expected}, got {scores} | {id_} | {answer}")
        for g in graded:
            if not isinstance(g, Exception):
                print(f"   {g['score']}: {g['reasoning']}")
    print(f"\nCost: {costs.report()}")


if __name__ == "__main__":
    asyncio.run(main())
