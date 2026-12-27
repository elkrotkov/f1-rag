# Retrieval check

- Date: 2026-12-27
- Commit: 5674cdd
- Embedding model: `intfloat/multilingual-e5-small`

## Main set

| # | Question | Expected document | Rank | Top 5 | Top 20 |
|---|---|---|---|---|---|
| 1 | Какой тип резины автомобиля использовал Макс Ферстапен в 2023 году на гран-при в Майами? | `2023-miami-tyre-strategy-max-verstappen` | 1 | yes | yes |
| 2 | Какая техническая команда лидировала в 2024 году в общем зачете на этапе гран-при Монако? | `2024-monaco-standings` | 5 | yes | yes |
| 3 | На каком повороте теряют максимальное количество времени гонщики формулы 1 на гран-при Сингапура в 2025 году? | `2025-singapore-performance-analysis` | 1 | yes | yes |
| 4 | Where Antonelli was born? | `2025-driver-profile-andrea-kimi-antonelli` | 1 | yes | yes |
| 5 | Кто выиграл чемпионат пилотов Формулы 1 в 2023 году? | `2023-driver-profile-max-verstappen` | 13 | NO | yes |
| 6 | Кто был лучшим в сезоне 23 года? | `2023-driver-profile-max-verstappen` | 73 | NO | NO |

**Totals:** 1st 3/6, top 5 4/6, top 20 5/6

Top 5 found:

1. Какой тип резины автомобиля использовал Макс Ферстапен в 2023 году на гран-при в Майами?
   - `2023-miami-tyre-strategy-max-verstappen`
   - `2023-miami-race-report`
   - `2023-miami-pit-stops`
   - `2023-miami-tyre-strategy-sergio-perez`
   - `2024-monaco-tyre-strategy-max-verstappen`
2. Какая техническая команда лидировала в 2024 году в общем зачете на этапе гран-при Монако?
   - `2024-monaco-weather`
   - `2024-monaco-race-report`
   - `2024-monaco-qualifying`
   - `2024-car-spec-alpine`
   - `2024-monaco-standings`
3. На каком повороте теряют максимальное количество времени гонщики формулы 1 на гран-при Сингапура в 2025 году?
   - `2025-singapore-performance-analysis`
   - `2025-regulations`
   - `2025-singapore-pit-stops`
   - `2025-singapore-qualifying`
   - `2025-singapore-weather`
4. Where Antonelli was born?
   - `2025-driver-profile-andrea-kimi-antonelli`
   - `2025-singapore-tyre-strategy-andrea-kimi-antonelli`
   - `2024-driver-profile-fernando-alonso`
   - `2025-driver-profile-fernando-alonso`
   - `2023-driver-profile-fernando-alonso`
5. Кто выиграл чемпионат пилотов Формулы 1 в 2023 году?
   - `2023-regulations`
   - `2023-miami-qualifying`
   - `2023-driver-profile-lewis-hamilton`
   - `2023-team-profile-mercedes`
   - `2023-miami-standings`
6. Кто был лучшим в сезоне 23 года?
   - `2023-car-spec-aston-martin`
   - `2023-car-spec-haas`
   - `2023-car-spec-ferrari`
   - `2024-driver-profile-fernando-alonso`
   - `2023-team-profile-aston-martin`

## Second set (10 English, then 10 Russian)

| # | Question | Expected document | Rank | Top 5 | Top 20 |
|---|---|---|---|---|---|
| 1 | What tyre compound did Max Verstappen use at the 2023 Miami GP? | `2023-miami-tyre-strategy-max-verstappen` | 1 | yes | yes |
| 2 | Which team was leading the overall standings in 2024 at the Monaco GP? | `2024-monaco-standings` | 2 | yes | yes |
| 3 | At which corner do F1 drivers lose the most time at the 2025 Singapore GP? | `2025-singapore-performance-analysis` | 1 | yes | yes |
| 4 | In which city was Andrea Kimi Antonelli born? | `2025-driver-profile-andrea-kimi-antonelli` | 1 | yes | yes |
| 5 | Who was the team principal of Haas in 2024? | `2024-team-profile-haas` | 1 | yes | yes |
| 6 | What major upgrade did the McLaren car get during the 2024 season? | `2024-car-spec-mclaren` | 1 | yes | yes |
| 7 | How fast do drivers go through the Portier corner in Monaco? | `monaco-turn-08` | 1 | yes | yes |
| 8 | How hot and humid was it at the 2025 Singapore Grand Prix? | `2025-singapore-weather` | 1 | yes | yes |
| 9 | How many pit stops were there in total at the 2023 Miami Grand Prix? | `2023-miami-pit-stops` | 1 | yes | yes |
| 10 | What was the pole position time at the 2024 Monaco Grand Prix? | `2024-monaco-qualifying` | 4 | yes | yes |
| 11 | Какой состав шин использовал Макс Ферстаппен на Гран-при Майами 2023 года? | `2023-miami-tyre-strategy-max-verstappen` | 2 | yes | yes |
| 12 | Какая команда лидировала в общем зачёте 2024 года на момент Гран-при Монако? | `2024-monaco-standings` | 3 | yes | yes |
| 13 | В каком повороте гонщики Формулы-1 теряют больше всего времени на Гран-при Сингапура 2025 года? | `2025-singapore-performance-analysis` | 1 | yes | yes |
| 14 | В каком городе родился Андреа Кими Антонелли? | `2025-driver-profile-andrea-kimi-antonelli` | 1 | yes | yes |
| 15 | Кто был руководителем команды Хаас в 2024 году? | `2024-team-profile-haas` | 1 | yes | yes |
| 16 | Какое крупное обновление получила машина Макларен по ходу сезона 2024 года? | `2024-car-spec-mclaren` | 1 | yes | yes |
| 17 | С какой скоростью гонщики проходят поворот Портье в Монако? | `monaco-turn-08` | 1 | yes | yes |
| 18 | Насколько жарко и влажно было на Гран-при Сингапура 2025 года? | `2025-singapore-weather` | 1 | yes | yes |
| 19 | Сколько всего пит-стопов было на Гран-при Майами 2023 года? | `2023-miami-pit-stops` | 1 | yes | yes |
| 20 | С каким временем был завоёван поул на Гран-при Монако 2024 года? | `2024-monaco-qualifying` | 4 | yes | yes |

**Totals:** 1st 15/20, top 5 20/20, top 20 20/20

Top 5 found:

1. What tyre compound did Max Verstappen use at the 2023 Miami GP?
   - `2023-miami-tyre-strategy-max-verstappen`
   - `2024-monaco-tyre-strategy-max-verstappen`
   - `2023-miami-tyre-strategy-sergio-perez`
   - `2023-miami-tyre-strategy-valtteri-bottas`
   - `2023-miami-tyre-strategy-lewis-hamilton`
2. Which team was leading the overall standings in 2024 at the Monaco GP?
   - `2024-monaco-race-report`
   - `2024-monaco-standings`
   - `2024-monaco-weather`
   - `2024-monaco-incidents`
   - `2024-team-profile-aston-martin`
3. At which corner do F1 drivers lose the most time at the 2025 Singapore GP?
   - `2025-singapore-performance-analysis`
   - `2025-singapore-race-report`
   - `2025-singapore-incidents`
   - `singapore-turn-02`
   - `2025-singapore-pit-stops`
4. In which city was Andrea Kimi Antonelli born?
   - `2025-driver-profile-andrea-kimi-antonelli`
   - `2025-singapore-tyre-strategy-andrea-kimi-antonelli`
   - `2025-singapore-qualifying`
   - `2024-team-profile-kick-sauber`
   - `2025-singapore-pit-stops`
5. Who was the team principal of Haas in 2024?
   - `2024-team-profile-haas`
   - `2025-team-profile-haas`
   - `2023-team-profile-haas`
   - `2024-car-spec-haas`
   - `2024-team-profile-mercedes`
6. What major upgrade did the McLaren car get during the 2024 season?
   - `2024-car-spec-mclaren`
   - `2024-team-profile-mclaren`
   - `2024-car-spec-aston-martin`
   - `2024-car-spec-haas`
   - `2025-car-spec-mclaren`
7. How fast do drivers go through the Portier corner in Monaco?
   - `monaco-turn-08`
   - `monaco-turn-07`
   - `monaco-turn-10`
   - `monaco-turn-02`
   - `monaco-turn-01`
8. How hot and humid was it at the 2025 Singapore Grand Prix?
   - `2025-singapore-weather`
   - `2025-singapore-race-report`
   - `circuit-singapore`
   - `2025-singapore-performance-analysis`
   - `2025-singapore-incidents`
9. How many pit stops were there in total at the 2023 Miami Grand Prix?
   - `2023-miami-pit-stops`
   - `2023-miami-race-report`
   - `2023-miami-incidents`
   - `2023-miami-qualifying`
   - `circuit-miami`
10. What was the pole position time at the 2024 Monaco Grand Prix?
   - `2024-monaco-race-report`
   - `2024-monaco-performance-analysis`
   - `2024-monaco-weather`
   - `2024-monaco-qualifying`
   - `2024-monaco-pit-stops`
11. Какой состав шин использовал Макс Ферстаппен на Гран-при Майами 2023 года?
   - `2023-miami-race-report`
   - `2023-miami-tyre-strategy-max-verstappen`
   - `2023-miami-pit-stops`
   - `2023-driver-profile-max-verstappen`
   - `2023-car-spec-red-bull-racing`
12. Какая команда лидировала в общем зачёте 2024 года на момент Гран-при Монако?
   - `2024-monaco-race-report`
   - `2024-monaco-qualifying`
   - `2024-monaco-standings`
   - `2024-monaco-weather`
   - `2024-monaco-incidents`
13. В каком повороте гонщики Формулы-1 теряют больше всего времени на Гран-при Сингапура 2025 года?
   - `2025-singapore-performance-analysis`
   - `2025-singapore-qualifying`
   - `2025-singapore-pit-stops`
   - `2025-singapore-incidents`
   - `2025-singapore-race-report`
14. В каком городе родился Андреа Кими Антонелли?
   - `2025-driver-profile-andrea-kimi-antonelli`
   - `2025-singapore-tyre-strategy-andrea-kimi-antonelli`
   - `2025-driver-profile-pierre-gasly`
   - `2025-driver-profile-george-russell`
   - `2025-driver-profile-gabriel-bortoleto`
15. Кто был руководителем команды Хаас в 2024 году?
   - `2024-team-profile-haas`
   - `2025-team-profile-haas`
   - `2023-team-profile-haas`
   - `2024-car-spec-haas`
   - `2024-driver-profile-kevin-magnussen`
16. Какое крупное обновление получила машина Макларен по ходу сезона 2024 года?
   - `2024-car-spec-mclaren`
   - `2024-team-profile-mclaren`
   - `2025-car-spec-mclaren`
   - `2024-car-spec-aston-martin`
   - `2025-team-profile-mclaren`
17. С какой скоростью гонщики проходят поворот Портье в Монако?
   - `monaco-turn-08`
   - `monaco-turn-07`
   - `monaco-turn-02`
   - `monaco-turn-10`
   - `monaco-turn-04`
18. Насколько жарко и влажно было на Гран-при Сингапура 2025 года?
   - `2025-singapore-weather`
   - `2024-monaco-weather`
   - `2025-singapore-race-report`
   - `2025-singapore-performance-analysis`
   - `2025-singapore-qualifying`
19. Сколько всего пит-стопов было на Гран-при Майами 2023 года?
   - `2023-miami-pit-stops`
   - `2023-miami-qualifying`
   - `2023-miami-race-report`
   - `2023-regulations`
   - `2023-miami-incidents`
20. С каким временем был завоёван поул на Гран-при Монако 2024 года?
   - `2024-monaco-performance-analysis`
   - `2024-monaco-weather`
   - `2024-monaco-race-report`
   - `2024-monaco-qualifying`
   - `monaco-turn-14`
