# Second search without the filter, and answer language

- Date: 2026-12-27
- Commit: 5674cdd, with uncommitted changes in `ask.py`
- Change: the LLM also returns `found` (true or false). If the filtered documents don't hold the
  answer, `ask.py` searches all documents once and answers again.

The first two tables were measured before the language fix, the third one after it.

## Singapore corner question, 12 runs

"На каком повороте теряют максимальное количество времени гонщики формулы 1 на гран-при Сингапура в 2025 году?"

| Filter's doc_type | Runs | Second search ran | Answered Turn 14 |
|---|---|---|---|
| `performance_analysis` (right) | 9 | 0 | 9 |
| `circuit_corner` (wrong) | 3 | 3 | 3 |

One of the 12 answers has a wrong detail: it says Turn 14 is taken at about 300 km/h. That is the
approach speed.

## Other questions, one run each

| Question | Found | Second search | Result |
|---|---|---|---|
| Какой тип резины автомобиля использовал Макс Ферстапен в 2023 году на гран-при в Майами? | yes | no | right |
| Какая техническая команда лидировала в 2024 году в общем зачете на этапе гран-при Монако? | yes | no | right |
| Where Antonelli was born? | yes | no | right |
| Кто выиграл чемпионат пилотов Формулы 1 в 2023 году? | no | yes | missed: the dataset has the answer |
| Кто был лучшим в сезоне 23 года? | no | yes | missed: the dataset has the answer |
| What's the capital of France? | no | no (no filter) | correctly declined |
| What was the weather like at the 2023 Monaco Grand Prix? | no | no (nothing fitted the filter, so all documents were already searched) | correctly declined, but in Russian (fixed below) |
| Who was the team principal of Haas in 2024? | yes | no | right |
| What was the pole position time at the 2024 Monaco Grand Prix? | yes | no | right |
| С какой скоростью гонщики проходят поворот Портье в Монако? | yes | no | right |
| Какое крупное обновление получила машина Макларен по ходу сезона 2024 года? | yes | no | right |

Every quote in these 23 runs is word for word in its document.

## After the language fix, 22 runs

The second search made Haiku answer some English questions in Russian (the Monaco 2023 weather
question: 8 of 8 repeats, against 0 of 8 before). Two changes in `ask.py`:

- The language rule now also says "An English question gets an English answer."
- The fixed English line "No information was found..." is gone. The answer says it in the user's language.

| Questions | Runs | Right language | Result |
|---|---|---|---|
| English, answer in the data | 5 | 5 | 5 right, one of them without its quote and source |
| English, answer not in the data (Monaco 2023 weather 3 times) | 7 | 7 | 7 clearly say so |
| Russian, answer in the data | 3 | 3 | 3 right |
| Russian, answer not in the data | 1 | 1 | clearly says so |
| Mixed Russian and English | 2 | 2 (Russian) | 2 right |
| German | 1 | 1 | right |
| Singapore corner question, in Russian | 3 | 3 | 3 right |

## Known problems

- Sometimes an answer has no quote or source, although the prompt asks for one.
- The 2023 champion questions still fail: the right document is not in the top 5 with or without
  the filter.
