# 40 documents on the second try

- Date: 2026-12-27
- Commit: 2617da8, with uncommitted changes in `ask.py`
- Reranker: `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`
- Change: if the answer is not in the best 5 documents, the LLM gets the best 40 of all 264 reranked
  documents (before: the best 5 of them).

"Wide rank" is the place of the right document when all 264 are reranked. Expected answers were
written down before the runs.

## Questions with an answer in the data

| Question | Wide rank | Runs | Right | Second try ran |
|---|---|---|---|---|
| **Target questions (0 of 5 right before)** | | | | |
| Кто выиграл чемпионат пилотов Формулы 1 в 2023 году? | 7 | 5 | 5 | 5 |
| Кто был лучшим в сезоне 23 года? | 38 | 5 | 5 | 5 |
| **New questions, not used to choose 40** | | | | |
| Кто выиграл чемпионат пилотов Формулы 1 в 2025 году? | 6 | 3 | 3 | 3 |
| Кто из пилотов занял последнее место в чемпионате 2023 года? | 21 | 3 | 3 | 3 |
| Who won the 2024 Formula 1 drivers' championship? | 3 | 3 | 3 | 0 |
| Какая команда выиграла Кубок конструкторов в 2023 году? | 3 | 3 | 3 | 0 |
| Which team won the 2024 constructors' championship? | 3 | 3 | 3 | 0 |
| Who came second in the 2024 drivers' championship? | 9 | 3 | 3 | 0 |
| **Questions that worked before** | | | | |
| Singapore corner question | 1 | 3 | 3 | 0 |
| Verstappen's tyres, Miami 2023 (Russian) | 1 | 1 | 1 | 0 |
| Leading team, Monaco 2024 (Russian) | 1 | 1 | 1 | 0 |
| Where Antonelli was born? | 1 | 1 | 1 | 0 |
| Who was the team principal of Haas in 2024? | 3 | 1 | 1 | 0 |
| What was the pole position time at the 2024 Monaco Grand Prix? | 1 | 1 | 1 | 0 |
| Speed through Portier (Russian) | 1 | 1 | 1 | 0 |
| Pit stops, Miami 2023 (Russian) | 1 | 1 | 1 | 0 |

## Questions with no answer in the data

| Question | Runs | Said it was not found | Second try ran |
|---|---|---|---|
| What's the capital of France? | 2 | 2 | 2 |
| What is Max Verstappen's salary? | 2 | 2 | 2 |
| Who won the 2022 Monaco Grand Prix? | 2 | 2 | 2 |

## Cost and time per question

| | Runs | Input tokens | Cost | Median time |
|---|---|---|---|---|
| First try only | 22 | 3,260 | $0.0005 | 20 s |
| With the second try (40 documents) | 22 | 17,735 | $0.0022 | 27 s |

## Known problems

- For the 2022 Monaco question, both answers wrongly said that the documents cover the 2023 Monaco
  Grand Prix.
- Small slips in the text: "Cite nothing." at the end of an answer (2 runs) and "Льюис Хэмилтон? Нет."
  at the start (2 runs).
- "Кто был лучшим в сезоне 23 года?" has its document at place 38 of 40, so it is close to the limit.
