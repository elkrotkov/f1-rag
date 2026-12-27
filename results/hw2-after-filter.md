# Retrieval check

- Date: 2026-12-27
- Commit: 5674cdd-dirty
- Embedding model: `intfloat/multilingual-e5-small`

## Main set

| # | Question | Expected document | Filter | Rank | Top 5 | Top 20 |
|---|---|---|---|---|---|---|
| 1 | Какой тип резины автомобиля использовал Макс Ферстапен в 2023 году на гран-при в Майами? | `2023-miami-tyre-strategy-max-verstappen` | seasons=2023, grand_prix=Miami, doc_type=tyre_strategy, drivers=Max Verstappen (1 documents) | 1 | yes | yes |
| 2 | Какая техническая команда лидировала в 2024 году в общем зачете на этапе гран-при Монако? | `2024-monaco-standings` | seasons=2024, grand_prix=Monaco, doc_type=standings (1 documents) | 1 | yes | yes |
| 3 | На каком повороте теряют максимальное количество времени гонщики формулы 1 на гран-при Сингапура в 2025 году? | `2025-singapore-performance-analysis` | seasons=2025, grand_prix=Singapore, doc_type=circuit_corner (19 documents) | FILTERED OUT | NO | NO |
| 4 | Where Antonelli was born? | `2025-driver-profile-andrea-kimi-antonelli` | doc_type=driver_profile, drivers=Andrea Kimi Antonelli (1 documents) | 1 | yes | yes |
| 5 | Кто выиграл чемпионат пилотов Формулы 1 в 2023 году? | `2023-driver-profile-max-verstappen` | seasons=2023, doc_type=driver_profile (20 documents) | 6 | NO | yes |
| 6 | Кто был лучшим в сезоне 23 года? | `2023-driver-profile-max-verstappen` | seasons=2023 (128 documents) | 31 | NO | NO |

**Totals:** 1st 3/6, top 5 3/6, top 20 4/6, filtered out 1/6

Top 5 found:

1. Какой тип резины автомобиля использовал Макс Ферстапен в 2023 году на гран-при в Майами?
   - `2023-miami-tyre-strategy-max-verstappen`
2. Какая техническая команда лидировала в 2024 году в общем зачете на этапе гран-при Монако?
   - `2024-monaco-standings`
3. На каком повороте теряют максимальное количество времени гонщики формулы 1 на гран-при Сингапура в 2025 году?
   - `singapore-turn-01`
   - `singapore-turn-07`
   - `singapore-turn-02`
   - `singapore-turn-10`
   - `singapore-turn-03`
4. Where Antonelli was born?
   - `2025-driver-profile-andrea-kimi-antonelli`
5. Кто выиграл чемпионат пилотов Формулы 1 в 2023 году?
   - `2023-driver-profile-lewis-hamilton`
   - `2023-driver-profile-valtteri-bottas`
   - `2023-driver-profile-george-russell`
   - `2023-driver-profile-fernando-alonso`
   - `2023-driver-profile-pierre-gasly`
6. Кто был лучшим в сезоне 23 года?
   - `2023-car-spec-aston-martin`
   - `2023-car-spec-haas`
   - `2023-car-spec-ferrari`
   - `2023-team-profile-aston-martin`
   - `2023-miami-standings`

## Second set (10 English, then 10 Russian)

| # | Question | Expected document | Filter | Rank | Top 5 | Top 20 |
|---|---|---|---|---|---|---|
| 1 | What tyre compound did Max Verstappen use at the 2023 Miami GP? | `2023-miami-tyre-strategy-max-verstappen` | seasons=2023, grand_prix=Miami, doc_type=tyre_strategy, drivers=Max Verstappen (1 documents) | 1 | yes | yes |
| 2 | Which team was leading the overall standings in 2024 at the Monaco GP? | `2024-monaco-standings` | seasons=2024, grand_prix=Monaco, doc_type=standings (1 documents) | 1 | yes | yes |
| 3 | At which corner do F1 drivers lose the most time at the 2025 Singapore GP? | `2025-singapore-performance-analysis` | seasons=2025, grand_prix=Singapore, doc_type=performance_analysis (1 documents) | 1 | yes | yes |
| 4 | In which city was Andrea Kimi Antonelli born? | `2025-driver-profile-andrea-kimi-antonelli` | doc_type=driver_profile, drivers=Andrea Kimi Antonelli (1 documents) | 1 | yes | yes |
| 5 | Who was the team principal of Haas in 2024? | `2024-team-profile-haas` | seasons=2024, doc_type=team_profile, teams=Haas (1 documents) | 1 | yes | yes |
| 6 | What major upgrade did the McLaren car get during the 2024 season? | `2024-car-spec-mclaren` | seasons=2024, doc_type=car_spec, teams=McLaren (1 documents) | 1 | yes | yes |
| 7 | How fast do drivers go through the Portier corner in Monaco? | `monaco-turn-08` | grand_prix=Monaco, doc_type=circuit_corner (19 documents) | 1 | yes | yes |
| 8 | How hot and humid was it at the 2025 Singapore Grand Prix? | `2025-singapore-weather` | seasons=2025, grand_prix=Singapore, doc_type=weather (1 documents) | 1 | yes | yes |
| 9 | How many pit stops were there in total at the 2023 Miami Grand Prix? | `2023-miami-pit-stops` | seasons=2023, grand_prix=Miami, doc_type=pit_stops (1 documents) | 1 | yes | yes |
| 10 | What was the pole position time at the 2024 Monaco Grand Prix? | `2024-monaco-qualifying` | seasons=2024, grand_prix=Monaco, doc_type=qualifying (1 documents) | 1 | yes | yes |
| 11 | Какой состав шин использовал Макс Ферстаппен на Гран-при Майами 2023 года? | `2023-miami-tyre-strategy-max-verstappen` | seasons=2023, grand_prix=Miami, doc_type=tyre_strategy, drivers=Max Verstappen (1 documents) | 1 | yes | yes |
| 12 | Какая команда лидировала в общем зачёте 2024 года на момент Гран-при Монако? | `2024-monaco-standings` | seasons=2024, grand_prix=Monaco, doc_type=standings (1 documents) | 1 | yes | yes |
| 13 | В каком повороте гонщики Формулы-1 теряют больше всего времени на Гран-при Сингапура 2025 года? | `2025-singapore-performance-analysis` | seasons=2025, grand_prix=Singapore, doc_type=performance_analysis (1 documents) | 1 | yes | yes |
| 14 | В каком городе родился Андреа Кими Антонелли? | `2025-driver-profile-andrea-kimi-antonelli` | doc_type=driver_profile, drivers=Andrea Kimi Antonelli (1 documents) | 1 | yes | yes |
| 15 | Кто был руководителем команды Хаас в 2024 году? | `2024-team-profile-haas` | seasons=2024, doc_type=team_profile, teams=Haas (1 documents) | 1 | yes | yes |
| 16 | Какое крупное обновление получила машина Макларен по ходу сезона 2024 года? | `2024-car-spec-mclaren` | seasons=2024, doc_type=car_spec, teams=McLaren (1 documents) | 1 | yes | yes |
| 17 | С какой скоростью гонщики проходят поворот Портье в Монако? | `monaco-turn-08` | grand_prix=Monaco, doc_type=circuit_corner (19 documents) | 1 | yes | yes |
| 18 | Насколько жарко и влажно было на Гран-при Сингапура 2025 года? | `2025-singapore-weather` | seasons=2025, grand_prix=Singapore, doc_type=weather (1 documents) | 1 | yes | yes |
| 19 | Сколько всего пит-стопов было на Гран-при Майами 2023 года? | `2023-miami-pit-stops` | seasons=2023, grand_prix=Miami, doc_type=pit_stops (1 documents) | 1 | yes | yes |
| 20 | С каким временем был завоёван поул на Гран-при Монако 2024 года? | `2024-monaco-qualifying` | seasons=2024, grand_prix=Monaco, doc_type=qualifying (1 documents) | 1 | yes | yes |

**Totals:** 1st 20/20, top 5 20/20, top 20 20/20, filtered out 0/20

Top 5 found:

1. What tyre compound did Max Verstappen use at the 2023 Miami GP?
   - `2023-miami-tyre-strategy-max-verstappen`
2. Which team was leading the overall standings in 2024 at the Monaco GP?
   - `2024-monaco-standings`
3. At which corner do F1 drivers lose the most time at the 2025 Singapore GP?
   - `2025-singapore-performance-analysis`
4. In which city was Andrea Kimi Antonelli born?
   - `2025-driver-profile-andrea-kimi-antonelli`
5. Who was the team principal of Haas in 2024?
   - `2024-team-profile-haas`
6. What major upgrade did the McLaren car get during the 2024 season?
   - `2024-car-spec-mclaren`
7. How fast do drivers go through the Portier corner in Monaco?
   - `monaco-turn-08`
   - `monaco-turn-07`
   - `monaco-turn-10`
   - `monaco-turn-02`
   - `monaco-turn-01`
8. How hot and humid was it at the 2025 Singapore Grand Prix?
   - `2025-singapore-weather`
9. How many pit stops were there in total at the 2023 Miami Grand Prix?
   - `2023-miami-pit-stops`
10. What was the pole position time at the 2024 Monaco Grand Prix?
   - `2024-monaco-qualifying`
11. Какой состав шин использовал Макс Ферстаппен на Гран-при Майами 2023 года?
   - `2023-miami-tyre-strategy-max-verstappen`
12. Какая команда лидировала в общем зачёте 2024 года на момент Гран-при Монако?
   - `2024-monaco-standings`
13. В каком повороте гонщики Формулы-1 теряют больше всего времени на Гран-при Сингапура 2025 года?
   - `2025-singapore-performance-analysis`
14. В каком городе родился Андреа Кими Антонелли?
   - `2025-driver-profile-andrea-kimi-antonelli`
15. Кто был руководителем команды Хаас в 2024 году?
   - `2024-team-profile-haas`
16. Какое крупное обновление получила машина Макларен по ходу сезона 2024 года?
   - `2024-car-spec-mclaren`
17. С какой скоростью гонщики проходят поворот Портье в Монако?
   - `monaco-turn-08`
   - `monaco-turn-07`
   - `monaco-turn-02`
   - `monaco-turn-10`
   - `monaco-turn-04`
18. Насколько жарко и влажно было на Гран-при Сингапура 2025 года?
   - `2025-singapore-weather`
19. Сколько всего пит-стопов было на Гран-при Майами 2023 года?
   - `2023-miami-pit-stops`
20. С каким временем был завоёван поул на Гран-при Монако 2024 года?
   - `2024-monaco-qualifying`
