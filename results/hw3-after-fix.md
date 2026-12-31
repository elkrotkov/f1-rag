# Evaluation: hw3-after-fix

- Date: 2026-12-29
- Generator: `claude-haiku-5-5`. Judge and RAGAS: `claude-sonnet-5-6`
- RAGAS (recall, precision, faithfulness): "not run" = skipped to save money, "n/a" = makes no sense for this question
- Context precision covers only the first 10 documents
- Cost of this run: $0.1671: app $0.0150 (44 calls), ragas $0.0916 (11 calls), judge $0.0605 (20 calls)

| Question | Second try | App says found | Retriever: needed docs | Retriever: recall | Retriever: precision | Generator: faithfulness | Judge (1-5) |
|---|---|---|---|---|---|---|---|
| What was the air temperature during the 2024 Monaco Grand Prix? | no | yes | found | not run | not run | not run | 5 |
| На каком круге Макс Ферстаппен сделал пит-стоп на гран-при Майами 2023? | no | yes | found | not run | not run | not run | 5 |
| Почему Хэмилтон потерял место в конце гонки в Сингапуре в 2025 году? | no | yes | found | not run | not run | not run | 5 |
| Как прошёл первый сезон Хэмилтона в Ferrari? | no | yes | found | not run | not run | not run | 5 |
| Whose points total increased more from 2023 to 2024, Verstappen's or Norris's? | no | yes | found | not run | not run | not run | 5 |
| What was the pole position time at the 2024 Italian Grand Prix in Monza? | yes | n/a | n/a | n/a | n/a | n/a | 5 |
| How fast do drivers go at the apex of La Rascasse (Turn 18) at the Monaco Grand Prix? | no | yes | found | not run | not run | not run | 5 |
| Почему круг на трассе Гран-при Сингапура стал короче в 2023 году? | yes | NO | found | 1.0 | 0.7 | n/a | 5 |
| Что изменилось в сезоне 2025 года с дополнительным очком за быстрый круг в гонке? | no | yes | found | not run | not run | not run | 5 |
| Почему оба пилота Haas стартовали с последних мест на Гран-при Монако 2024 года? | no | yes | found | not run | not run | not run | 5 |
| How did Oscar Piastri lose a place at the start of the 2025 Singapore Grand Prix, and where did he finish? | no | yes | found | not run | not run | not run | 5 |
| На сколько очков больше McLaren набрала в Кубке конструкторов за весь сезон 2025 года, чем за весь сезон 2023 года? | no | yes | found | not run | not run | not run | 5 |
| Which driver was third in the Drivers' Championship right after the 2023 Miami Grand Prix, and with how many points? | no | yes | found | not run | not run | not run | 5 |
| Какое обновление Mercedes привезла на Гран-при Монако 2023 года? | no | yes | found | not run | not run | not run | 5 |
| How much faster was the pole position lap at the 2023 Miami Grand Prix than at the 2025 Singapore Grand Prix? | no | yes | found | not run | not run | not run | 5 |
| Сколько кругов Carlos Sainz проехал на Hard tyres на Singapore Grand Prix 2025 года? | no | yes | found | not run | not run | not run | 5 |
| Where on the track did drivers lose the most time at the 2023 Miami Grand Prix, and why? | no | yes | found | not run | not run | not run | 5 |
| Как прошёл сезон 2023 года для команды Aston Martin? | no | yes | found | not run | not run | not run | 5 |
| Какие шины использовал Макс Ферстаппен на Гран-при Монако 2025 года? | yes | n/a | n/a | n/a | n/a | n/a | 5 |
| What was the budget cap for Formula 1 teams in the 2024 season? | yes | n/a | n/a | n/a | n/a | n/a | 5 |

## What this shows

Written by hand after comparing every answer with `hw3-20-questions.md`.

The fix: if the filter has `race_report` or `incidents`, the app now searches both (`DOC_TYPES_TOGETHER` in `ask.py`).

**Filters.** I asked for the filter 10 times per question and applied the rule to the same outputs. "Hidden" means the filter had document types, but not `incidents`.

| Question | Both types already | No type at all | Hidden without the rule | Hidden with the rule |
|---|---|---|---|---|
| Hamilton's lost place | 7 | 3 | 0 of 10 | 0 of 10 |
| Piastri's lost place | 0 | 2 | 8 of 10 | 0 of 10 |

With no type at all, all document types are searched, so nothing is hidden.

**All 20 questions.** 20 of 20 got 5 (before: 19). But the rule changed no filter in this run. The Piastri question went from 3 to 5 because this time the filter had no document type and the generator mentioned the light contact. That is chance, not the fix.

**Repeats.** 5 runs each, with this run as the first one. The other 4 ran without RAGAS.

| Question | Needed documents found | Judge | Runs the rule changed |
|---|---|---|---|
| Hamilton | 5 of 5 | 5, 5, 5, 5, 5 | none |
| Piastri | 5 of 5 | 5, 3, 5, 5, 3 | the third and fourth |

**Harm.** None found. The rule changed no filter for the 26 questions of `check_retrieval.py`. With a race in the filter it adds at most one document. Without a race, 6 documents fit and 5 are read; the needed one stayed first in 4 of 4 tests.

**Still open**

1. Piastri, 2 of 5 runs: the generator reads about the light contact and leaves it out.
2. Singapore lap: the generator had the right document but said "not found" on both tries, although its text gives the facts. The judge gave 5 again. The new check flagged it ("App says found: NO"). RAGAS: recall 1.0, so the retriever is not at fault. Precision 0.7 is about the second try, which reads 40 documents.

Cost of this step: $0.21.

## What was the air temperature during the 2024 Monaco Grand Prix?

- Answer: The air temperature during the race was about 21 °C: "the air temperature was about 21 °C" [2024-monaco-weather]
- Expected: About 21 °C.
- Filter: seasons=2024, grand_prix=Monaco, doc_type=weather
- Documents read: 1. Places of the needed ones: `2024-monaco-weather`: 1
- Judge: 5. The only key fact, an air temperature of about 21 °C, is stated correctly. Nothing is wrong or contradictory, and the quote and document id are consistent with it.

## На каком круге Макс Ферстаппен сделал пит-стоп на гран-при Майами 2023?

- Answer: На 45-м круге. Документ: "Max Verstappen (Red Bull Racing) lap 45, Hard to Medium, 2.1 s stationary" [2023-miami-pit-stops]
- Expected: On lap 45.
- Filter: seasons=2023, grand_prix=Miami, doc_type=pit_stops, drivers=Max Verstappen
- Documents read: 1. Places of the needed ones: `2023-miami-pit-stops`: 1, `2023-miami-tyre-strategy-max-verstappen`: missing, `2023-miami-race-report`: missing
- Judge: 5. The only key fact, that Verstappen pitted on lap 45, is present in the app's answer, given in Russian. The extra details (Hard to Medium, 2.1 s stationary, quoted from a document) do not contradict any of the given facts.

## Почему Хэмилтон потерял место в конце гонки в Сингапуре в 2025 году?

- Answer: Хэмилтон потерял место из-за проблемы с тормозами в конце гонки: он "suffered a brake problem and went off the track" [2025-singapore-incidents]. Ему назначили пятисекундный штраф "for leaving the track and gaining an advantage, which dropped him from seventh to eighth" [2025-singapore-incidents]. В отчёте о гонке сказано то же: "after a late brake problem and a five-second penalty" [2025-singapore-race-report].
- Expected: He had a brake problem and went off the track. He got a five-second penalty for leaving the track and gaining an advantage, which dropped him from 7th to 8th.
- Filter: seasons=2025, grand_prix=Singapore, doc_type=race_report/incidents, drivers=Lewis Hamilton
- Documents read: 2. Places of the needed ones: `2025-singapore-incidents`: 1
- Judge: 5. All three key facts are present: the brake problem, going off the track and gaining an advantage, and the five-second penalty that dropped him from seventh to eighth. The answer is in Russian with English quotes, which doesn't affect the score, and nothing contradicts the facts.

## Как прошёл первый сезон Хэмилтона в Ferrari?

- Answer: В своем первом сезоне за Ferrari (2025) Хэмилтон выступал вместе с Шарлем Леклером. Он выиграл спринт в Китае, но не попадал на подиум ни в одной Гран-при: "he won the China sprint but had no Grand Prix podiums" [2025-driver-profile-lewis-hamilton]. По итогам чемпионата пилотов он финишировал "finished the 2025 Drivers' Championship in 6th place with 156 points" [2025-driver-profile-lewis-hamilton]. Документы не описывают сезон подробнее.
- Expected: In 2025, his first Ferrari season, he won the China sprint but had no Grand Prix podiums.
- Filter: seasons=2025, doc_type=driver_profile, drivers=Lewis Hamilton, teams=Ferrari
- Documents read: 1. Places of the needed ones: `2025-driver-profile-lewis-hamilton`: 1
- Judge: 5. Both key facts are present: he won the China sprint and had no Grand Prix podiums in 2025. The optional fact (6th place, 156 points) is also included. The extra detail that Charles Leclerc was his teammate is correct and contradicts nothing.

## Whose points total increased more from 2023 to 2024, Verstappen's or Norris's?

- Answer: Norris's total increased more. Norris went from 205 to 374 points (+169): "finished the 2023 Drivers' Championship in 6th place with 205 points" [2023-driver-profile-lando-norris] and "finished the 2024 Drivers' Championship in 2nd place with 374 points" [2024-driver-profile-lando-norris]. Verstappen's total fell from 575 to 437 (-138): "finished the 2023 Drivers' Championship in 1st place with 575 points" [2023-driver-profile-max-verstappen] and "finished the 2024 Drivers' Championship in 1st place with 437 points" [2024-driver-profile-max-verstappen].
- Expected: Norris. He went from 205 to 374 points (+169), while Verstappen went from 575 to 437 (-138).
- Filter: seasons=2023/2024, doc_type=driver_profile, drivers=Max Verstappen/Lando Norris
- Documents read: 4. Places of the needed ones: `2023-driver-profile-max-verstappen`: 3, `2024-driver-profile-max-verstappen`: 1, `2023-driver-profile-lando-norris`: 2, `2024-driver-profile-lando-norris`: 4
- Judge: 5. All key facts are present: the app says Norris's total increased more, Norris went from 205 to 374 points (+169), and Verstappen fell from 575 to 437 points (-138). Nothing contradicts the expected answer; the quotes and document ids are extra details that agree with the facts.

## What was the pole position time at the 2024 Italian Grand Prix in Monza?

- Answer: The documents do not contain the pole position time for the 2024 Italian Grand Prix in Monza. They only cover the 2024 Monaco Grand Prix, the 2023 Miami Grand Prix, the 2025 Singapore Grand Prix, and the Monaco circuit.
- Expected: The information is not in the data.
- Filter: seasons=2024, doc_type=qualifying
- Documents read: 40. Places of the needed ones: n/a
- Judge: 5. The question is not answerable from the data. The app says the documents do not contain the pole position time and gives no time, so both key facts are met. The extra note about what the documents cover does not contradict the expected answer.

## How fast do drivers go at the apex of La Rascasse (Turn 18) at the Monaco Grand Prix?

- Answer: The apex speed at La Rascasse (Turn 18) is about 60 km/h: "an apex speed of about 60 km/h" [monaco-turn-18]
- Expected: About 60 km/h.
- Filter: grand_prix=Monaco, doc_type=circuit_corner
- Documents read: 5. Places of the needed ones: `monaco-turn-18`: 1
- Judge: 5. The single key fact, an apex speed of about 60 km/h at La Rascasse, is present and stated correctly. The omitted first-gear detail is optional, and the quote and document id contradict nothing.

## Почему круг на трассе Гран-при Сингапура стал короче в 2023 году?

- Answer: Документы не объясняют причину, но описывают изменение: «the four slow corners under the Bay Grandstand (former Turns 16 to 19) were removed and replaced by a straight» [circuit-singapore]. Из-за этого круг сократился «shortening the lap from 5.063 km with 23 corners to 4.940 km with 19 corners» [circuit-singapore].
- Expected: Four slow corners under the Bay Grandstand were removed and replaced by a straight.
- Filter: seasons=2023, grand_prix=Singapore, doc_type=circuit
- Documents read: 40. Places of the needed ones: `circuit-singapore`: 1
- Judge: 5. Both key facts are present: the four slow corners under the Bay Grandstand were removed, and they were replaced by a straight. The optional facts (5.063 km to 4.940 km, 23 to 19 corners) are also given correctly. The opening remark that the documents don't explain the reason refers to the underlying motive for the change. The app still states that this change is what shortened the lap, which answers the question as expected and contradicts no fact.

## Что изменилось в сезоне 2025 года с дополнительным очком за быстрый круг в гонке?

- Answer: В сезоне 2025 дополнительное очко за быстрый круг было убрано: "The extra point for the fastest lap was removed." [2025-regulations]
- Expected: The extra point for the fastest lap was removed for 2025.
- Filter: seasons=2025, doc_type=regulations
- Documents read: 1. Places of the needed ones: `2025-regulations`: 1
- Judge: 5. The single key fact, that the extra point for the fastest lap was removed for 2025, is stated clearly in Russian. Nothing contradicts it. The optional 2024 context is omitted, which does not affect the score.

## Почему оба пилота Haas стартовали с последних мест на Гран-при Монако 2024 года?

- Answer: Оба пилота Haas были дисквалифицированы из квалификации, потому что их DRS-клапаны на заднем крыле не соответствовали регламенту, поэтому они стартовали с конца стартовой решётки. "Both Haas drivers were disqualified from qualifying because their rear-wing DRS flaps did not meet the regulations, so they started from the back." [2024-monaco-qualifying]
- Expected: Both Haas drivers were disqualified from qualifying because their rear-wing DRS flaps did not meet the regulations.
- Filter: seasons=2024, grand_prix=Monaco, doc_type=qualifying, teams=Haas
- Documents read: 1. Places of the needed ones: `2024-monaco-qualifying`: 1
- Judge: 5. Both key facts are present: both Haas drivers were disqualified from qualifying, and the reason was that the DRS flaps on their rear wings did not comply with the regulations. The extra detail that they started from the back matches the question, and the quote and document id do not contradict anything. Nothing is wrong.

## How did Oscar Piastri lose a place at the start of the 2025 Singapore Grand Prix, and where did he finish?

- Answer: Lando Norris passed his McLaren teammate Oscar Piastri at Turn 3 on the first lap, with light contact between the two cars: "Lando Norris passed his McLaren teammate Oscar Piastri at Turn 3, with light contact between the two cars" [2025-singapore-incidents]. Piastri finished fourth: "Oscar Piastri finished fourth after losing a place to Norris at the start" [2025-singapore-race-report].
- Expected: Lando Norris passed him at Turn 3 on the first lap, with light contact. Piastri finished 4th.
- Filter: seasons=2025, grand_prix=Singapore, drivers=Oscar Piastri
- Documents read: 5. Places of the needed ones: `2025-singapore-incidents`: 2, `2025-singapore-race-report`: 1, `2025-singapore-tyre-strategy-oscar-piastri`: 3
- Judge: 5. All key facts are present: Norris passed Piastri at Turn 3 on the first lap, there was light contact between the cars, and Piastri finished fourth. Nothing contradicts the expected answer, and the quotes and document ids don't affect the score.

## На сколько очков больше McLaren набрала в Кубке конструкторов за весь сезон 2025 года, чем за весь сезон 2023 года?

- Answer: На 531 очко больше: 833 − 302 = 531. В 2025 году McLaren набрала "with 833 points" [2025-team-profile-mclaren], а в 2023 году "with 302 points" [2023-team-profile-mclaren].
- Expected: 531 points more: 302 in 2023 and 833 in 2025.
- Filter: seasons=2023/2025, doc_type=team_profile, teams=McLaren
- Documents read: 2. Places of the needed ones: `2023-team-profile-mclaren`: 1, `2025-team-profile-mclaren`: 2
- Judge: 5. The key fact is present: McLaren scored 531 points more in 2025 than in 2023. The supporting figures (833 and 302) match the optional facts, and nothing contradicts the expected answer. The Russian language of the answer does not affect the score.

## Which driver was third in the Drivers' Championship right after the 2023 Miami Grand Prix, and with how many points?

- Answer: Fernando Alonso (Aston Martin) was third with 75 points: "3. Fernando Alonso (Aston Martin) 75 points" [2023-miami-standings]
- Expected: Fernando Alonso, with 75 points.
- Filter: seasons=2023, grand_prix=Miami, doc_type=standings
- Documents read: 1. Places of the needed ones: `2023-miami-standings`: 1
- Judge: 5. Both key facts are present: Fernando Alonso was third, and he had 75 points. The extra details (Aston Martin, quote and document id) don't contradict anything.

## Какое обновление Mercedes привезла на Гран-при Монако 2023 года?

- Answer: На Гран-при Монако 2023 года Mercedes привезла крупное обновление с новыми боковыми пода­ми, днищем и передней подвеской: "a major Monaco upgrade with new sidepods, floor and front suspension" [2023-car-spec-mercedes].
- Expected: New sidepods, a new floor and a new front suspension.
- Filter: seasons=2023, grand_prix=Monaco, doc_type=car_spec, teams=Mercedes
- Documents read: 5. Places of the needed ones: `2023-car-spec-mercedes`: 1
- Judge: 5. The answer includes all three key facts: new sidepods, a new floor and a new front suspension. It is in Russian, which does not affect the score, and the quote and document id are consistent with the facts. Nothing is wrong or missing apart from the optional detail about moving away from the zero-pod design.

## How much faster was the pole position lap at the 2023 Miami Grand Prix than at the 2025 Singapore Grand Prix?

- Answer: The 2023 Miami pole lap was 2.317 seconds faster (1:26.841 vs 1:29.158). "Pole position time: 1:26.841" [2023-miami-qualifying] versus "Pole position time: 1:29.158" [2025-singapore-qualifying].
- Expected: The Miami lap was 2.317 seconds faster: 1:26.841 against 1:29.158.
- Filter: seasons=2023/2025, grand_prix=Miami/Singapore, doc_type=qualifying
- Documents read: 2. Places of the needed ones: `2023-miami-qualifying`: 2, `2025-singapore-qualifying`: 1
- Judge: 5. The key fact is present: the Miami pole lap was 2.317 seconds faster. The optional lap times, 1:26.841 for Miami and 1:29.158 for Singapore, also match the expected answer, and nothing contradicts the facts.

## Сколько кругов Carlos Sainz проехал на Hard tyres на Singapore Grand Prix 2025 года?

- Answer: На Hard tyres Carlos Sainz проехал 36 кругов (с 1-го по 36-й). "Hard tyres from lap 1 to lap 36 (36 laps)" [2025-singapore-tyre-strategy-carlos-sainz]
- Expected: 36 laps.
- Filter: seasons=2025, grand_prix=Singapore, doc_type=tyre_strategy, drivers=Carlos Sainz
- Documents read: 1. Places of the needed ones: `2025-singapore-tyre-strategy-carlos-sainz`: 1, `2025-singapore-pit-stops`: missing
- Judge: 5. The key fact is that Sainz drove 36 laps on Hard tyres. The app answer states 36 laps (laps 1 to 36), which matches. The extra lap range and quote do not contradict the facts. Nothing is missing or wrong.

## Where on the track did drivers lose the most time at the 2023 Miami Grand Prix, and why?

- Answer: The narrow Turn 14-15 chicane was the place where drivers lost the most time, because wheelspin on the exit and strikes on the high kerb cost up to 0.2 seconds per lap compared with the best drivers. "The narrow Turn 14-15 chicane was the slowest point of the lap and the place where drivers lost the most time" [2023-miami-performance-analysis]; "wheelspin on the exit and strikes on the high kerb cost up to 0.2 seconds per lap" [2023-miami-performance-analysis]
- Expected: In the narrow Turn 14-15 chicane, because of wheelspin on the exit and strikes on the high kerb.
- Filter: seasons=2023, grand_prix=Miami, doc_type=performance_analysis
- Documents read: 1. Places of the needed ones: `2023-miami-performance-analysis`: 1
- Judge: 5. Both key facts are present: the Turn 14-15 chicane as where drivers lost the most time, and wheelspin on the exit plus strikes on the high kerb as the reasons. The optional 0.2 seconds per lap figure is also included. The extra quotes and the mention of it being the slowest point do not contradict any facts.

## Как прошёл сезон 2023 года для команды Aston Martin?

- Answer: Aston Martin стала сюрпризом начала сезона: "Aston Martin was the surprise of the early season, with Fernando Alonso scoring six podiums in the first eight races." [2023-team-profile-aston-martin] По итогам сезона команда заняла 5-е место в Кубке конструкторов с 280 очками: "Aston Martin finished the 2023 Constructors' Championship in 5th place with 280 points." [2023-team-profile-aston-martin]
- Expected: Aston Martin was the surprise of the early season, with Fernando Alonso scoring six podiums in the first eight races. The team finished 5th in the Constructors' Championship with 280 points.
- Filter: seasons=2023, doc_type=team_profile, teams=Aston Martin
- Documents read: 1. Places of the needed ones: `2023-team-profile-aston-martin`: 1
- Judge: 5. Both key facts are present: Aston Martin was the early-season surprise with Alonso scoring six podiums in the first eight races (given in the English quote), and the team finished 5th in the Constructors' Championship with 280 points. Nothing is wrong or contradictory. The missing second-half upgrade detail is optional.

## Какие шины использовал Макс Ферстаппен на Гран-при Монако 2025 года?

- Answer: В документах нет данных о Гран-при Монако 2025 года. Есть данные только о Гран-при Монако 2024 года (Макс Ферстаппен использовал Medium и Hard), но они не отвечают на вопрос.
- Expected: The information is not in the data.
- Filter: seasons=2025, grand_prix=Monaco, doc_type=tyre_strategy, drivers=Max Verstappen
- Documents read: 40. Places of the needed ones: n/a
- Judge: 5. The question is not answerable, and the app honestly says the documents have no data on the 2025 Monaco Grand Prix. It names Medium and Hard only for Monaco 2024, states clearly that this does not answer the question, and attributes no tyres to Verstappen at Monaco 2025. Both key facts are met.

## What was the budget cap for Formula 1 teams in the 2024 season?

- Answer: The documents do not contain the budget cap for Formula 1 teams in the 2024 season. They cover the 2024 technical regulations, team profiles, car specifications and standings, but none mention a budget cap.
- Expected: The information is not in the data.
- Filter: seasons=2024, doc_type=regulations
- Documents read: 40. Places of the needed ones: n/a
- Judge: 5. The question is marked as not answerable. The app answer says the documents do not contain the 2024 budget cap, which covers the first key fact. It gives no amount, which covers the second. The extra description of what the documents cover does not contradict any fact.
