# Evaluation: hw3-20-questions

- Date: 2026-12-29
- Generator: `claude-haiku-5-5`. Judge and RAGAS: `claude-sonnet-5-6`
- RAGAS (recall, precision, faithfulness): "not run" = skipped to save money, "n/a" = makes no sense for this question
- Context precision covers only the first 10 documents
- Cost of this run: $0.1130: app $0.0148 (44 calls), ragas $0.0334 (5 calls), judge $0.0648 (20 calls)

| Question | Second try | Retriever: needed docs | Retriever: recall | Retriever: precision | Generator: faithfulness | Judge (1-5) |
|---|---|---|---|---|---|---|
| What was the air temperature during the 2024 Monaco Grand Prix? | no | found | not run | not run | not run | 5 |
| На каком круге Макс Ферстаппен сделал пит-стоп на гран-при Майами 2023? | no | found | not run | not run | not run | 5 |
| Почему Хэмилтон потерял место в конце гонки в Сингапуре в 2025 году? | no | found | not run | not run | not run | 5 |
| Как прошёл первый сезон Хэмилтона в Ferrari? | no | found | not run | not run | not run | 5 |
| Whose points total increased more from 2023 to 2024, Verstappen's or Norris's? | no | found | not run | not run | not run | 5 |
| What was the pole position time at the 2024 Italian Grand Prix in Monza? | yes | n/a | n/a | n/a | n/a | 5 |
| How fast do drivers go at the apex of La Rascasse (Turn 18) at the Monaco Grand Prix? | no | found | not run | not run | not run | 5 |
| Почему круг на трассе Гран-при Сингапура стал короче в 2023 году? | yes | found | not run | not run | n/a | 5 |
| Что изменилось в сезоне 2025 года с дополнительным очком за быстрый круг в гонке? | no | found | not run | not run | not run | 5 |
| Почему оба пилота Haas стартовали с последних мест на Гран-при Монако 2024 года? | no | found | not run | not run | not run | 5 |
| How did Oscar Piastri lose a place at the start of the 2025 Singapore Grand Prix, and where did he finish? | no | found | 1.0 | 1.0 | 1.0 | 3 |
| На сколько очков больше McLaren набрала в Кубке конструкторов за весь сезон 2025 года, чем за весь сезон 2023 года? | no | found | not run | not run | not run | 5 |
| Which driver was third in the Drivers' Championship right after the 2023 Miami Grand Prix, and with how many points? | no | found | not run | not run | not run | 5 |
| Какое обновление Mercedes привезла на Гран-при Монако 2023 года? | no | found | not run | not run | not run | 5 |
| How much faster was the pole position lap at the 2023 Miami Grand Prix than at the 2025 Singapore Grand Prix? | no | found | not run | not run | not run | 5 |
| Сколько кругов Carlos Sainz проехал на Hard tyres на Singapore Grand Prix 2025 года? | no | found | not run | not run | not run | 5 |
| Where on the track did drivers lose the most time at the 2023 Miami Grand Prix, and why? | no | found | not run | not run | not run | 5 |
| Как прошёл сезон 2023 года для команды Aston Martin? | no | found | not run | not run | not run | 5 |
| Какие шины использовал Макс Ферстаппен на Гран-при Монако 2025 года? | yes | n/a | n/a | n/a | n/a | 5 |
| What was the budget cap for Formula 1 teams in the 2024 season? | yes | n/a | n/a | n/a | n/a | 5 |

## What this shows

Written by hand after reading all 20 answers and checking them against the data. One run per question.

- 19 of 20 answers got 5, one got 3. The retriever found the needed documents for all 17 questions that have an answer in the data, and all 3 unanswerable questions got an honest "not found".
- I agree with 19 of the 20 judge scores. The 5 for the Singapore lap question (first problem below) is too generous.
- One run is not proof: the app can answer the same question differently next time. I repeated the two problem questions once, without RAGAS.

**1. Why the Singapore lap became shorter: generator, and the judge missed it.** The filter was right and `circuit-singapore` was the only document in the first try, but the generator still said "not found", so the app read 40 documents. After that:

| Run | Final answer | Judge |
|---|---|---|
| 1 | Gives the right facts, but says "the documents do not give the reason" and `found` is false | 5 |
| 2 | Correct | 5 |

The judge sees only the text, not `found`. The free check and the RAGAS rule don't look at `found` either, so nothing flagged this answer. The question may also be unclear: "why" can mean what changed on the track, or why the organisers changed it.

**2. How Piastri lost a place: a different part failed in each run.**

| Run | Filter: document type | `2025-singapore-incidents` | Judge | Part at fault |
|---|---|---|---|---|
| 1 | race_report, incidents | found | 3 | Generator: left out the light contact, although it had read it |
| 2 | race_report | MISSED | 3 | Retriever: the filter hid the document |

In run 2 the generator gave a partial answer with `found` true, so there was no second try. The Hamilton question failed the same way in one of its three runs in `hw3-first-run.md`. In run 1, RAGAS gave 1.0 for everything: the documents were right and nothing was invented, but no RAGAS score here shows that the answer left something out. The judge did. If the light contact becomes an optional fact, run 1 would have all key facts, but run 2 would still miss Turn 3.

Cost with the two repeats: $0.123.

## What was the air temperature during the 2024 Monaco Grand Prix?

- Answer: The air temperature during the race was about 21 °C: "the air temperature was about 21 °C" [2024-monaco-weather]
- Expected: About 21 °C.
- Filter: seasons=2024, grand_prix=Monaco, doc_type=weather
- Documents read: 1. Places of the needed ones: `2024-monaco-weather`: 1
- Judge: 5. The only key fact, an air temperature of about 21 °C, is stated correctly. Nothing is wrong or contradictory; the quote and document id are extra details that don't affect the score.

## На каком круге Макс Ферстаппен сделал пит-стоп на гран-при Майами 2023?

- Answer: Макс Ферстаппен сделал пит-стоп на 45-м круге: "Max Verstappen (Red Bull Racing) lap 45" [2023-miami-pit-stops]
- Expected: On lap 45.
- Filter: seasons=2023, grand_prix=Miami, doc_type=pit_stops, drivers=Max Verstappen
- Documents read: 1. Places of the needed ones: `2023-miami-pit-stops`: 1, `2023-miami-tyre-strategy-max-verstappen`: missing, `2023-miami-race-report`: missing
- Judge: 5. The only key fact is that Verstappen made his pit stop on lap 45. The app's answer, in Russian, states lap 45, with a supporting quote and document id. Nothing is missing or wrong.

## Почему Хэмилтон потерял место в конце гонки в Сингапуре в 2025 году?

- Answer: Поздно в гонке у Хэмилтона возникла проблема с тормозами, и он выехал за пределы трассы: "suffered a brake problem and went off the track" [2025-singapore-incidents]. За это он получил пятисекундный штраф за выезд за пределы трассы и получение преимущества: "he received a five-second time penalty for leaving the track and gaining an advantage" [2025-singapore-incidents], из-за которого он опустился с седьмого места на восьмое: "which dropped him from seventh to eighth" [2025-singapore-incidents].
- Expected: He had a brake problem and went off the track. He got a five-second penalty for leaving the track and gaining an advantage, which dropped him from 7th to 8th.
- Filter: seasons=2025, grand_prix=Singapore, doc_type=race_report/incidents, drivers=Lewis Hamilton
- Documents read: 2. Places of the needed ones: `2025-singapore-incidents`: 1
- Judge: 5. All three key facts are present: the brake problem, going off the track and gaining an advantage, and the five-second penalty that dropped him from seventh to eighth. Nothing contradicts the expected answer. The answer is in Russian, which does not affect the score.

## Как прошёл первый сезон Хэмилтона в Ferrari?

- Answer: В первом сезоне за Ferrari (2025) Хэмилтон выиграл спринт в Китае, но ни одного подиума в Гран-при не получил: "In his first Ferrari season he won the China sprint but had no Grand Prix podiums" [2025-driver-profile-lewis-hamilton]. По итогам сезона он занял 6-е место в чемпионате пилотов с 156 очками: "Lewis Hamilton finished the 2025 Drivers' Championship in 6th place with 156 points" [2025-driver-profile-lewis-hamilton]. Документы не содержат подробностей о других гонках сезона.
- Expected: In 2025, his first Ferrari season, he won the China sprint but had no Grand Prix podiums.
- Filter: seasons=2025, doc_type=driver_profile, drivers=Lewis Hamilton, teams=Ferrari
- Documents read: 1. Places of the needed ones: `2025-driver-profile-lewis-hamilton`: 1
- Judge: 5. Both key facts are present: Hamilton won the China sprint and had no Grand Prix podiums in his first Ferrari season (2025). The optional fact (6th place, 156 points) is also included and matches. The note that the documents lack details on other races contradicts nothing. No wrong information.

## Whose points total increased more from 2023 to 2024, Verstappen's or Norris's?

- Answer: Norris's points increased more, since Verstappen's total fell. Norris went from 205 to 374 points (+169): "Lando Norris finished the 2023 Drivers' Championship in 6th place with 205 points." [2023-driver-profile-lando-norris] and "Lando Norris finished the 2024 Drivers' Championship in 2nd place with 374 points." [2024-driver-profile-lando-norris]. Verstappen dropped from 575 to 437 points: "Max Verstappen finished the 2023 Drivers' Championship in 1st place with 575 points." [2023-driver-profile-max-verstappen] and "Max Verstappen finished the 2024 Drivers' Championship in 1st place with 437 points." [2024-driver-profile-max-verstappen].
- Expected: Norris. He went from 205 to 374 points (+169), while Verstappen went from 575 to 437 (-138).
- Filter: seasons=2023/2024, doc_type=driver_profile, drivers=Max Verstappen/Lando Norris
- Documents read: 4. Places of the needed ones: `2023-driver-profile-max-verstappen`: 3, `2024-driver-profile-max-verstappen`: 1, `2023-driver-profile-lando-norris`: 2, `2024-driver-profile-lando-norris`: 4
- Judge: 5. All key facts are present: the answer says Norris's total increased more, gives Norris going from 205 to 374 points (+169), and Verstappen going from 575 to 437. The 138-point loss isn't stated as a number, but the drop and both totals are given, so the fact is conveyed. Nothing is wrong.

## What was the pole position time at the 2024 Italian Grand Prix in Monza?

- Answer: The documents do not contain the pole position time for the 2024 Italian Grand Prix in Monza. They only cover the 2024 Monaco Grand Prix, the 2023 Miami Grand Prix and the 2025 Singapore Grand Prix.
- Expected: The information is not in the data.
- Filter: seasons=2024, doc_type=qualifying
- Documents read: 40. Places of the needed ones: n/a
- Judge: 5. The question is not answerable from the data. The app honestly says the documents do not contain the pole position time and gives no time, so both key facts are met. The extra note about which races are covered does not contradict any fact.

## How fast do drivers go at the apex of La Rascasse (Turn 18) at the Monaco Grand Prix?

- Answer: The apex speed at La Rascasse (Turn 18) is about 60 km/h: "apex speed of about 60 km/h" [monaco-turn-18]
- Expected: About 60 km/h.
- Filter: grand_prix=Monaco, doc_type=circuit_corner
- Documents read: 5. Places of the needed ones: `monaco-turn-18`: 1
- Judge: 5. The app answer states that the apex speed at La Rascasse (Turn 18) is about 60 km/h, which matches the only key fact. The optional first-gear detail is missing, which does not affect the score. Nothing is wrong or contradictory.

## Почему круг на трассе Гран-при Сингапура стал короче в 2023 году?

- Answer: Документы не указывают причину. Они описывают только изменение: "the four slow corners under the Bay Grandstand (former Turns 16 to 19) were removed and replaced by a straight, shortening the lap from 5.063 km with 23 corners to 4.940 km with 19 corners" [circuit-singapore]. Причина этого изменения в документах не указана.
- Expected: Four slow corners under the Bay Grandstand were removed and replaced by a straight.
- Filter: seasons=2023, grand_prix=Singapore, doc_type=circuit
- Documents read: 40. Places of the needed ones: `circuit-singapore`: 1
- Judge: 5. Both key facts are present: the four slow corners under the Bay Grandstand were removed, and they were replaced by a straight. The optional lap length and corner count figures are also given and match. The app says the documents give no reason, which is an awkward framing, since the removal of those corners is itself why the lap got shorter. That remark refers to why the layout was changed and contradicts none of the key facts, and the answer to the question is fully delivered.

## Что изменилось в сезоне 2025 года с дополнительным очком за быстрый круг в гонке?

- Answer: В сезоне 2025 дополнительное очко за быстрый круг было убрано. "The extra point for the fastest lap was removed." [2025-regulations]
- Expected: The extra point for the fastest lap was removed for 2025.
- Filter: seasons=2025, doc_type=regulations
- Documents read: 1. Places of the needed ones: `2025-regulations`: 1
- Judge: 5. The app answer says that the extra point for the fastest lap was removed in the 2025 season, which matches the only key fact. There are no incorrect statements. The optional detail about the 2024 rule is absent, which does not affect the score.

## Почему оба пилота Haas стартовали с последних мест на Гран-при Монако 2024 года?

- Answer: Оба пилота Haas были дисквалифицированы из квалификации, потому что их DRS-закрылки на заднем антикрыле не соответствовали регламенту, поэтому они стартовали с конца стартовой решетки. "Both Haas drivers were disqualified from qualifying because their rear-wing DRS flaps did not meet the regulations, so they started from the back." [2024-monaco-qualifying]
- Expected: Both Haas drivers were disqualified from qualifying because their rear-wing DRS flaps did not meet the regulations.
- Filter: seasons=2024, grand_prix=Monaco, doc_type=qualifying, drivers=Kevin Magnussen/Nico Hülkenberg, teams=Haas
- Documents read: 1. Places of the needed ones: `2024-monaco-qualifying`: 1
- Judge: 5. The app answer, in Russian, states that both Haas drivers were disqualified from qualifying and that the reason was rear-wing DRS flaps not complying with the regulations. Both key facts are present. The added note that they started from the back matches the question, and nothing contradicts the facts.

## How did Oscar Piastri lose a place at the start of the 2025 Singapore Grand Prix, and where did he finish?

- Answer: Oscar Piastri lost a place to his McLaren teammate Lando Norris at the start: "Norris passed his McLaren teammate Oscar Piastri at Turn 3" [2025-singapore-incidents]. He finished fourth: "Oscar Piastri finished fourth after losing a place to Norris at the start" [2025-singapore-race-report].
- Expected: Lando Norris passed him at Turn 3 on the first lap, with light contact. Piastri finished 4th.
- Filter: seasons=2025, grand_prix=Singapore, doc_type=race_report/incidents, drivers=Oscar Piastri
- Documents read: 2. Places of the needed ones: `2025-singapore-incidents`: 2, `2025-singapore-race-report`: 1, `2025-singapore-tyre-strategy-oscar-piastri`: missing
- Judge: 3. The answer says Norris passed Piastri at Turn 3 at the start, which covers the first key fact, and that Piastri finished fourth, which covers the third. It does not mention the light contact between the two cars, so one whole key fact is missing. Nothing stated is wrong.

## На сколько очков больше McLaren набрала в Кубке конструкторов за весь сезон 2025 года, чем за весь сезон 2023 года?

- Answer: На 531 очко больше. В 2025 году McLaren "finished the 2025 Constructors' Championship in 1st place with 833 points" [2025-team-profile-mclaren], а в 2023 году "finished the 2023 Constructors' Championship in 4th place with 302 points" [2023-team-profile-mclaren]. 833 − 302 = 531.
- Expected: 531 points more: 302 in 2023 and 833 in 2025.
- Filter: seasons=2023/2025, doc_type=team_profile, teams=McLaren
- Documents read: 2. Places of the needed ones: `2023-team-profile-mclaren`: 1, `2025-team-profile-mclaren`: 2
- Judge: 5. The app answer states McLaren scored 531 points more in 2025 than in 2023, matching the key fact. The supporting figures, 833 points in 2025 and 302 in 2023, match the optional facts, and the subtraction is correct. The mentioned championship positions are extra details that do not contradict the facts.

## Which driver was third in the Drivers' Championship right after the 2023 Miami Grand Prix, and with how many points?

- Answer: Fernando Alonso (Aston Martin) was third with 75 points: "3. Fernando Alonso (Aston Martin) 75 points" [2023-miami-standings]
- Expected: Fernando Alonso, with 75 points.
- Filter: seasons=2023, grand_prix=Miami, doc_type=standings
- Documents read: 1. Places of the needed ones: `2023-miami-standings`: 1
- Judge: 5. Both key facts are present: Fernando Alonso was third, and he had 75 points. The extra details (Aston Martin, the quote and the document id) don't contradict the facts, and nothing is wrong or missing.

## Какое обновление Mercedes привезла на Гран-при Монако 2023 года?

- Answer: На Гран-при Монако 2023 года Mercedes привезла крупное обновление с новыми боковыми коробами (sidepods), днищем и передней подвеской: "a major Monaco upgrade with new sidepods, floor and front suspension" [2023-car-spec-mercedes]. Также Mercedes перешла от конструкции "zero-pod" к обычным боковым коробам с нисходящим потоком: "switched to conventional downwashing sidepods from Monaco" [2023-car-spec-mercedes].
- Expected: New sidepods, a new floor and a new front suspension.
- Filter: seasons=2023, grand_prix=Monaco, doc_type=car_spec, teams=Mercedes
- Documents read: 5. Places of the needed ones: `2023-car-spec-mercedes`: 1
- Judge: 5. All three key facts are present: new sidepods, a new floor, and a new front suspension. The optional fact about moving from zero-pod to conventional downwashing sidepods is also included. Nothing contradicts the expected answer.

## How much faster was the pole position lap at the 2023 Miami Grand Prix than at the 2025 Singapore Grand Prix?

- Answer: The 2023 Miami pole lap was 2.317 seconds faster. Singapore 2025: "Pole position time: 1:29.158" [2025-singapore-qualifying]. Miami 2023: "Pole position time: 1:26.841" [2023-miami-qualifying]. Difference: 1:29.158 − 1:26.841 = 2.317 seconds.
- Expected: The Miami lap was 2.317 seconds faster: 1:26.841 against 1:29.158.
- Filter: seasons=2023/2025, grand_prix=Miami/Singapore, doc_type=qualifying
- Documents read: 2. Places of the needed ones: `2023-miami-qualifying`: 2, `2025-singapore-qualifying`: 1
- Judge: 5. The key fact, that the Miami pole lap was 2.317 seconds faster, is present and correct. The optional pole times (1:26.841 for Miami and 1:29.158 for Singapore) are also given and match. Nothing contradicts the expected answer.

## Сколько кругов Carlos Sainz проехал на Hard tyres на Singapore Grand Prix 2025 года?

- Answer: Carlos Sainz проехал на Hard tyres 36 кругов (с 1-го по 36-й). "Hard tyres from lap 1 to lap 36 (36 laps)" [2025-singapore-tyre-strategy-carlos-sainz]
- Expected: 36 laps.
- Filter: seasons=2025, grand_prix=Singapore, doc_type=tyre_strategy, drivers=Carlos Sainz
- Documents read: 1. Places of the needed ones: `2025-singapore-tyre-strategy-carlos-sainz`: 1, `2025-singapore-pit-stops`: missing
- Judge: 5. The key fact, that Sainz drove 36 laps on Hard tyres, is present and correct. The added detail about laps 1 to 36 and the quote do not contradict the facts.

## Where on the track did drivers lose the most time at the 2023 Miami Grand Prix, and why?

- Answer: The narrow Turn 14-15 chicane was the place where drivers lost the most time, because wheelspin on the exit and strikes on the high kerb cost up to 0.2 seconds per lap compared with the best drivers. "The narrow Turn 14-15 chicane was the slowest point of the lap and the place where drivers lost the most time" [2023-miami-performance-analysis] "wheelspin on the exit and strikes on the high kerb cost up to 0.2 seconds per lap" [2023-miami-performance-analysis]
- Expected: In the narrow Turn 14-15 chicane, because of wheelspin on the exit and strikes on the high kerb.
- Filter: seasons=2023, grand_prix=Miami, doc_type=performance_analysis
- Documents read: 1. Places of the needed ones: `2023-miami-performance-analysis`: 1
- Judge: 5. Both key facts are present: the Turn 14-15 chicane as where drivers lost the most time, and wheelspin on the exit plus high kerb strikes as the reasons. The optional 0.2 s per lap figure is included. Nothing contradicts the expected facts.

## Как прошёл сезон 2023 года для команды Aston Martin?

- Answer: Команда стала сюрпризом начала сезона: "Aston Martin was the surprise of the early season, with Fernando Alonso scoring six podiums in the first eight races." [2023-team-profile-aston-martin] В итоге команда заняла 5-е место в Кубке конструкторов с 280 очками: "Aston Martin finished the 2023 Constructors' Championship in 5th place with 280 points." [2023-team-profile-aston-martin]
- Expected: Aston Martin was the surprise of the early season, with Fernando Alonso scoring six podiums in the first eight races. The team finished 5th in the Constructors' Championship with 280 points.
- Filter: seasons=2023, doc_type=team_profile, teams=Aston Martin
- Documents read: 1. Places of the needed ones: `2023-team-profile-aston-martin`: 1
- Judge: 5. Both key facts are present: Aston Martin was the surprise of the early season with Alonso scoring six podiums in the first eight races, and the team finished 5th in the Constructors' Championship with 280 points. Nothing is wrong or contradictory. The missing note about second-half upgrades is optional. The English quotes within a Russian answer don't affect the score.

## Какие шины использовал Макс Ферстаппен на Гран-при Монако 2025 года?

- Answer: В предоставленных документах нет данных о Гран-при Монако 2025 года. Есть данные о Гран-при Монако 2024 года (например, Макс Ферстаппен использовал Medium и Hard), но они не отвечают на вопрос.
- Expected: The information is not in the data.
- Filter: seasons=2025, grand_prix=Monaco, doc_type=tyre_strategy, drivers=Max Verstappen
- Documents read: 40. Places of the needed ones: n/a
- Judge: 5. The question is not answerable. The app honestly says the documents have no data about the 2025 Monaco Grand Prix, and it names no tyres as Verstappen's tyres for that race. The extra mention of Medium and Hard is clearly attributed to Monaco 2024 and marked as not answering the question, so it does not contradict the key facts.

## What was the budget cap for Formula 1 teams in the 2024 season?

- Answer: The documents do not contain the budget cap for Formula 1 teams in the 2024 season. They cover the 2024 regulations, team profiles, car specifications, and standings, but none mention a budget cap.
- Expected: The information is not in the data.
- Filter: seasons=2024, doc_type=regulations
- Documents read: 40. Places of the needed ones: n/a
- Judge: 5. The question is not answerable from the data. The app says the documents do not contain the budget cap for 2024, which meets the first key fact, and it gives no amount, which meets the second. The extra detail about what the documents cover doesn't contradict any fact.
