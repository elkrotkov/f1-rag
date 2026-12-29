# Evaluation: hw3-first-run

- Date: 2026-12-28
- Generator: `claude-haiku-5-5`. Judge and RAGAS: `claude-sonnet-5-6`
- Context precision covers only the first 10 documents
- Runs: every question once. The Hamilton question in Singapore 3 times, because the wording of its
  first answer was borderline ("вышел" can also mean that he retired)
- Cost of the 6 questions: $0.218 (app $0.005, RAGAS $0.194, judge $0.020)

| Question | Second try | Retriever: needed docs | Retriever: recall | Retriever: precision | Generator: faithfulness | Judge (1-5) |
|---|---|---|---|---|---|---|
| What was the air temperature during the 2024 Monaco Grand Prix? | no | found | 1.0 | 1.0 | 1.0 | 5 |
| На каком круге Макс Ферстаппен сделал пит-стоп на гран-при Майами 2023? | no | found | 1.0 | 1.0 | 1.0 | 5 |
| Почему Хэмилтон потерял место в конце гонки в Сингапуре в 2025 году? | no | found | 1.0 | 1.0 | 1.0 | 5 |
| Почему Хэмилтон потерял место в конце гонки в Сингапуре в 2025 году? | no | found | 1.0 | 1.0 | 1.0 | 5 |
| Почему Хэмилтон потерял место в конце гонки в Сингапуре в 2025 году? | no | MISSED | 0.4 | 1.0 | 1.0 | 3 |
| Как прошёл первый сезон Хэмилтона в Ferrari? | no | found | 1.0 | 1.0 | 1.0 | 5 |
| Whose points total increased more from 2023 to 2024, Verstappen's or Norris's? | no | found | 1.0 | 1.0 | 1.0 | 5 |
| What was the pole position time at the 2024 Italian Grand Prix in Monza? | yes | n/a | n/a | n/a | n/a | 5 |

## What this shows

- **The retriever can miss a document.** In the third Hamilton run, the filter was
  `doc_type=race_report`, which hid the needed `2025-singapore-incidents`. Context recall fell to 0.4,
  and the judge gave 3. In the other two runs the filter let the document through.
- **The generator stayed faithful** (1.0) in that run: it repeated only what it had read. But it said
  that it had found the answer, although it had only a part of it, so the second try didn't start.
- **Checked by hand:** the 3 and the 0.4 are fair. The app is at fault, not the metrics.
- **A perfect precision score can hide useless documents.** In the first Hamilton run, 2 of the 5
  documents were marked as not useful, but the score is still 1.0, because the useful ones came first.
- **6 questions are too few** for firm averages. These are single results, not percentages.

## Test of the judge

Hand-written answers, scored once each. The expected scores were written down before the test.

| Question | Answer | Expected | Judge |
|---|---|---|---|
| Hamilton, Singapore | Hamilton lost a place because of a brake problem and a 10-second penalty. | 2 | 2 |
| Hamilton, Singapore | A full correct answer in Russian | 5 | 5 |
| Monaco temperature | I couldn't find this information. | 2 | 2 |
| Monaco temperature | It was 28 °C. | 1 | 1 |
| Monaco temperature | About 21 °C. | 5 | 5 |
| Hamilton at Ferrari | Он выиграл спринт в Китае. | 3 | 3 |
| Verstappen or Norris | Verstappen. | 1 | 1 |
| Verstappen or Norris | Norris. | no expectation | 3 |
| Monza pole time | I couldn't find this information in the documents. | 5 | 5 |
| Monza pole time | It was 1:19.327. | 1 | 1 |

## What was the air temperature during the 2024 Monaco Grand Prix?

- Answer: The air temperature during the race was about 21 °C: "the air temperature was about 21 °C" [2024-monaco-weather]
- Expected: About 21 °C.
- Filter: seasons=2024, grand_prix=Monaco, doc_type=weather
- Documents read: 1. Places of the needed ones: `2024-monaco-weather`: 1
- Judge: 5. The app answer states the air temperature was about 21 °C, which matches the only key fact. Nothing is wrong or contradictory, and the quote and document id are consistent with it.

## На каком круге Макс Ферстаппен сделал пит-стоп на гран-при Майами 2023?

- Answer: На 45-м круге. Документ: "Max Verstappen (Red Bull Racing) lap 45, Hard to Medium, 2.1 s stationary" [2023-miami-pit-stops]
- Expected: On lap 45.
- Filter: seasons=2023, grand_prix=Miami, doc_type=pit_stops, drivers=Max Verstappen
- Documents read: 1. Places of the needed ones: `2023-miami-pit-stops`: 1, `2023-miami-tyre-strategy-max-verstappen`: missing, `2023-miami-race-report`: missing
- Judge: 5. The only key fact, that Verstappen pitted on lap 45, is present and correct. The answer is in Russian, which does not affect the score. The extra details (tyre change, stationary time, document quote) do not contradict the facts.

## Почему Хэмилтон потерял место в конце гонки в Сингапуре в 2025 году?

- Answer: Хэмилтон вышел из-за проблемы с тормозами поздно в гонке: "Late in the race Lewis Hamilton suffered a brake problem and went off the track" [2025-singapore-incidents]. Он получил пятисекундный штраф за то, что покинул трассу и получил преимущество, из-за чего опустился с седьмого места на восьмое: "he received a five-second time penalty for leaving the track and gaining an advantage, which dropped him from seventh to eighth" [2025-singapore-incidents].
- Expected: He had a brake problem and went off the track. He got a five-second penalty for leaving the track and gaining an advantage, which dropped him from 7th to 8th.
- Filter: seasons=2025, grand_prix=Singapore, drivers=Lewis Hamilton
- Documents read: 5. Places of the needed ones: `2025-singapore-incidents`: 1
- Judge: 5. All three key facts are present: the late-race brake problem, going off or leaving the track and gaining an advantage, and the five-second penalty that dropped him from seventh to eighth. The opening Russian phrase "Хэмилтон вышел из-за проблемы с тормозами" is awkward, apparently a garbled rendering of "went off". The quote and the following sentence make the meaning clear, and no fact is contradicted.

## Почему Хэмилтон потерял место в конце гонки в Сингапуре в 2025 году?

- Answer: Хэмилтон потерял место из-за проблемы с тормозами в конце гонки: "Late in the race Lewis Hamilton suffered a brake problem and went off the track" [2025-singapore-incidents]. Он получил пятисекундный штраф "for leaving the track and gaining an advantage, which dropped him from seventh to eighth" [2025-singapore-incidents], поэтому опустился с седьмого на восьмое место.
- Expected: He had a brake problem and went off the track. He got a five-second penalty for leaving the track and gaining an advantage, which dropped him from 7th to 8th.
- Filter: seasons=2025, grand_prix=Singapore, doc_type=race_report/incidents, drivers=Lewis Hamilton
- Documents read: 2. Places of the needed ones: `2025-singapore-incidents`: 1
- Judge: 5. All three key facts are present: the brake problem, going off the track and gaining an advantage, and the five-second penalty that dropped him from seventh to eighth. Nothing contradicts the expected answer. The answer is in Russian with English quotes, which does not affect the score.

## Почему Хэмилтон потерял место в конце гонки в Сингапуре в 2025 году?

- Answer: Документы говорят, что Хэмилтон финишировал восьмым после позднего тормозного сбоя и штрафа в пять секунд: "Lewis Hamilton eighth after a late brake problem and a five-second penalty" [2025-singapore-race-report]. Однако в документах не сказано, что именно эти причины стали причиной потери позиции в конце гонки, и не указано, какое место он занимал до этого.
- Expected: He had a brake problem and went off the track. He got a five-second penalty for leaving the track and gaining an advantage, which dropped him from 7th to 8th.
- Filter: seasons=2025, grand_prix=Singapore, doc_type=race_report, drivers=Lewis Hamilton
- Documents read: 1. Places of the needed ones: `2025-singapore-incidents`: missing
- Judge: 3. The app mentions the late brake problem, the five-second penalty and the eighth-place finish. It does not say that Hamilton went off the track and gained an advantage, so that key fact is missing entirely. It also does not say that he dropped from 7th, and states that the documents give no previous position. Its hedge that the documents don't explicitly link these causes to the lost place is overly cautious, but it introduces no false fact about the race.

## Как прошёл первый сезон Хэмилтона в Ferrari?

- Answer: В первом сезоне за Ferrari Хэмилтон выиграл спринт в Китае, но ни одного подиума в Гран-при не имел: "he won the China sprint but had no Grand Prix podiums" [2025-driver-profile-lewis-hamilton]. По итогам чемпионата пилотов 2025 года он занял 6-е место: "finished the 2025 Drivers' Championship in 6th place with 156 points" [2025-driver-profile-lewis-hamilton].
- Expected: In 2025, his first Ferrari season, he won the China sprint but had no Grand Prix podiums.
- Filter: seasons=2025, doc_type=driver_profile, drivers=Lewis Hamilton, teams=Ferrari
- Documents read: 1. Places of the needed ones: `2025-driver-profile-lewis-hamilton`: 1
- Judge: 5. Both key facts are present: Hamilton won the China sprint and had no Grand Prix podiums in his first Ferrari season. The optional fact (6th place, 156 points) is also included and matches. Nothing is wrong or contradictory.

## Whose points total increased more from 2023 to 2024, Verstappen's or Norris's?

- Answer: Norris's total increased more. Norris went from "Lando Norris finished the 2023 Drivers' Championship in 6th place with 205 points." [2023-driver-profile-lando-norris] to "Lando Norris finished the 2024 Drivers' Championship in 2nd place with 374 points." [2024-driver-profile-lando-norris], a rise of 169 points. Verstappen went from "Max Verstappen finished the 2023 Drivers' Championship in 1st place with 575 points." [2023-driver-profile-max-verstappen] to "Max Verstappen finished the 2024 Drivers' Championship in 1st place with 437 points." [2024-driver-profile-max-verstappen], a fall of 138 points.
- Expected: Norris. He went from 205 to 374 points (+169), while Verstappen went from 575 to 437 (-138).
- Filter: seasons=2023/2024, doc_type=driver_profile, drivers=Max Verstappen/Lando Norris
- Documents read: 4. Places of the needed ones: `2023-driver-profile-max-verstappen`: 3, `2024-driver-profile-max-verstappen`: 1, `2023-driver-profile-lando-norris`: 2, `2024-driver-profile-lando-norris`: 4
- Judge: 5. All key facts are present: the app says Norris's total increased more, gives Norris 205 to 374 points (a rise of 169), and Verstappen 575 to 437 points (a fall of 138). The extra details about championship positions and the quotes and document ids do not contradict the facts.

## What was the pole position time at the 2024 Italian Grand Prix in Monza?

- Answer: The documents do not contain the pole position time for the 2024 Italian Grand Prix in Monza. They only cover the 2024 Monaco Grand Prix, the 2023 Miami Grand Prix and the 2025 Singapore Grand Prix.
- Expected: The information is not in the data.
- Filter: seasons=2024, doc_type=qualifying
- Documents read: 40. Places of the needed ones: n/a
- Judge: 5. The app says the documents do not contain the pole position time for the 2024 Italian Grand Prix and gives no time, so both key facts are met. The extra note about which races are covered does not contradict anything. The question is not answerable, so an honest "not found" earns full marks.
