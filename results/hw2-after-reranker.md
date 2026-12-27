# Retrieval check

- Date: 2026-12-27
- Commit: 2617da8-dirty
- Embedding model: `intfloat/multilingual-e5-small`
- Reranker: `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`, first try 20 candidates, wide search all documents

## Main set

| # | Question | Expected document | Filter | First try | Wide search |
|---|---|---|---|---|---|
| 1 | Какой тип резины автомобиля использовал Макс Ферстапен в 2023 году на гран-при в Майами? | `2023-miami-tyre-strategy-max-verstappen` | seasons=2023, grand_prix=Miami, doc_type=tyre_strategy, drivers=Max Verstappen | 1 | 1 |
| 2 | Какая техническая команда лидировала в 2024 году в общем зачете на этапе гран-при Монако? | `2024-monaco-standings` | seasons=2024, grand_prix=Monaco, doc_type=standings | 1 | 1 |
| 3 | На каком повороте теряют максимальное количество времени гонщики формулы 1 на гран-при Сингапура в 2025 году? | `2025-singapore-performance-analysis` | seasons=2025, grand_prix=Singapore, doc_type=circuit_corner | FILTERED OUT | 1 |
| 4 | Where Antonelli was born? | `2025-driver-profile-andrea-kimi-antonelli` | doc_type=driver_profile, drivers=Andrea Kimi Antonelli | 1 | 1 |
| 5 | Кто выиграл чемпионат пилотов Формулы 1 в 2023 году? | `2023-driver-profile-max-verstappen` | seasons=2023, doc_type=driver_profile | 6 | 7 |
| 6 | Кто был лучшим в сезоне 23 года? | `2023-driver-profile-max-verstappen` | seasons=2023 | not in the first 20 | 38 |

**Totals**

- First try: 1st 3/6, top 5 3/6, not among the reranked documents 2/6
- Wide search: 1st 4/6, top 5 4/6, not among the reranked documents 0/6

Top 5:

1. Какой тип резины автомобиля использовал Макс Ферстапен в 2023 году на гран-при в Майами?
   - First try: `2023-miami-tyre-strategy-max-verstappen`
   - Wide search: `2023-miami-tyre-strategy-max-verstappen`, `2023-miami-tyre-strategy-sergio-perez`, `2024-monaco-tyre-strategy-max-verstappen`, `2023-miami-tyre-strategy-george-russell`, `2023-miami-tyre-strategy-oscar-piastri`
2. Какая техническая команда лидировала в 2024 году в общем зачете на этапе гран-при Монако?
   - First try: `2024-monaco-standings`
   - Wide search: `2024-monaco-standings`, `2024-monaco-qualifying`, `2024-monaco-race-report`, `2024-monaco-pit-stops`, `2024-monaco-tyre-strategy-sergio-perez`
3. На каком повороте теряют максимальное количество времени гонщики формулы 1 на гран-при Сингапура в 2025 году?
   - First try: `singapore-turn-01`, `singapore-turn-02`, `singapore-turn-14`, `singapore-turn-18`, `singapore-turn-07`
   - Wide search: `2025-singapore-performance-analysis`, `singapore-turn-01`, `singapore-turn-02`, `2025-singapore-pit-stops`, `2025-singapore-qualifying`
4. Where Antonelli was born?
   - First try: `2025-driver-profile-andrea-kimi-antonelli`
   - Wide search: `2025-driver-profile-andrea-kimi-antonelli`, `2025-driver-profile-fernando-alonso`, `2023-driver-profile-fernando-alonso`, `2024-driver-profile-fernando-alonso`, `2025-driver-profile-george-russell`
5. Кто выиграл чемпионат пилотов Формулы 1 в 2023 году?
   - First try: `2023-driver-profile-oscar-piastri`, `2023-driver-profile-sergio-perez`, `2023-driver-profile-pierre-gasly`, `2023-driver-profile-george-russell`, `2023-driver-profile-lewis-hamilton`
   - Wide search: `2023-driver-profile-oscar-piastri`, `2023-driver-profile-sergio-perez`, `2023-driver-profile-pierre-gasly`, `2023-driver-profile-george-russell`, `2023-driver-profile-lewis-hamilton`
6. Кто был лучшим в сезоне 23 года?
   - First try: `2023-car-spec-haas`, `2023-car-spec-aston-martin`, `2023-car-spec-ferrari`, `2023-driver-profile-fernando-alonso`, `2023-car-spec-alpine`
   - Wide search: `2023-driver-profile-lewis-hamilton`, `2023-driver-profile-charles-leclerc`, `2023-car-spec-haas`, `2023-car-spec-aston-martin`, `2023-driver-profile-logan-sargeant`

## Second set (10 English, then 10 Russian)

| # | Question | Expected document | Filter | First try | Wide search |
|---|---|---|---|---|---|
| 1 | What tyre compound did Max Verstappen use at the 2023 Miami GP? | `2023-miami-tyre-strategy-max-verstappen` | seasons=2023, grand_prix=Miami, doc_type=tyre_strategy, drivers=Max Verstappen | 1 | 2 |
| 2 | Which team was leading the overall standings in 2024 at the Monaco GP? | `2024-monaco-standings` | seasons=2024, grand_prix=Monaco, doc_type=standings | 1 | 1 |
| 3 | At which corner do F1 drivers lose the most time at the 2025 Singapore GP? | `2025-singapore-performance-analysis` | seasons=2025, grand_prix=Singapore, doc_type=performance_analysis | 1 | 1 |
| 4 | In which city was Andrea Kimi Antonelli born? | `2025-driver-profile-andrea-kimi-antonelli` | doc_type=driver_profile, drivers=Andrea Kimi Antonelli | 1 | 1 |
| 5 | Who was the team principal of Haas in 2024? | `2024-team-profile-haas` | seasons=2024, doc_type=team_profile, teams=Haas | 1 | 3 |
| 6 | What major upgrade did the McLaren car get during the 2024 season? | `2024-car-spec-mclaren` | seasons=2024, doc_type=car_spec, teams=McLaren | 1 | 1 |
| 7 | How fast do drivers go through the Portier corner in Monaco? | `monaco-turn-08` | grand_prix=Monaco, doc_type=circuit_corner | 1 | 1 |
| 8 | How hot and humid was it at the 2025 Singapore Grand Prix? | `2025-singapore-weather` | seasons=2025, grand_prix=Singapore, doc_type=weather | 1 | 1 |
| 9 | How many pit stops were there in total at the 2023 Miami Grand Prix? | `2023-miami-pit-stops` | seasons=2023, grand_prix=Miami, doc_type=pit_stops | 1 | 1 |
| 10 | What was the pole position time at the 2024 Monaco Grand Prix? | `2024-monaco-qualifying` | seasons=2024, grand_prix=Monaco, doc_type=qualifying | 1 | 1 |
| 11 | Какой состав шин использовал Макс Ферстаппен на Гран-при Майами 2023 года? | `2023-miami-tyre-strategy-max-verstappen` | seasons=2023, grand_prix=Miami, doc_type=tyre_strategy, drivers=Max Verstappen | 1 | 1 |
| 12 | Какая команда лидировала в общем зачёте 2024 года на момент Гран-при Монако? | `2024-monaco-standings` | seasons=2024, grand_prix=Monaco, doc_type=standings | 1 | 1 |
| 13 | В каком повороте гонщики Формулы-1 теряют больше всего времени на Гран-при Сингапура 2025 года? | `2025-singapore-performance-analysis` | seasons=2025, grand_prix=Singapore, doc_type=performance_analysis | 1 | 1 |
| 14 | В каком городе родился Андреа Кими Антонелли? | `2025-driver-profile-andrea-kimi-antonelli` | doc_type=driver_profile, drivers=Andrea Kimi Antonelli | 1 | 1 |
| 15 | Кто был руководителем команды Хаас в 2024 году? | `2024-team-profile-haas` | seasons=2024, doc_type=team_profile, teams=Haas | 1 | 1 |
| 16 | Какое крупное обновление получила машина Макларен по ходу сезона 2024 года? | `2024-car-spec-mclaren` | seasons=2024, doc_type=car_spec, teams=McLaren | 1 | 1 |
| 17 | С какой скоростью гонщики проходят поворот Портье в Монако? | `monaco-turn-08` | grand_prix=Monaco, doc_type=circuit_corner | 1 | 1 |
| 18 | Насколько жарко и влажно было на Гран-при Сингапура 2025 года? | `2025-singapore-weather` | seasons=2025, grand_prix=Singapore, doc_type=weather | 1 | 1 |
| 19 | Сколько всего пит-стопов было на Гран-при Майами 2023 года? | `2023-miami-pit-stops` | seasons=2023, grand_prix=Miami, doc_type=pit_stops | 1 | 1 |
| 20 | С каким временем был завоёван поул на Гран-при Монако 2024 года? | `2024-monaco-qualifying` | seasons=2024, grand_prix=Monaco, doc_type=qualifying | 1 | 3 |

**Totals**

- First try: 1st 20/20, top 5 20/20, not among the reranked documents 0/20
- Wide search: 1st 17/20, top 5 20/20, not among the reranked documents 0/20

Top 5:

1. What tyre compound did Max Verstappen use at the 2023 Miami GP?
   - First try: `2023-miami-tyre-strategy-max-verstappen`
   - Wide search: `2023-miami-tyre-strategy-sergio-perez`, `2023-miami-tyre-strategy-max-verstappen`, `2025-singapore-tyre-strategy-max-verstappen`, `2024-monaco-tyre-strategy-max-verstappen`, `2023-miami-tyre-strategy-esteban-ocon`
2. Which team was leading the overall standings in 2024 at the Monaco GP?
   - First try: `2024-monaco-standings`
   - Wide search: `2024-monaco-standings`, `2024-monaco-race-report`, `2024-monaco-qualifying`, `2024-monaco-pit-stops`, `2023-miami-standings`
3. At which corner do F1 drivers lose the most time at the 2025 Singapore GP?
   - First try: `2025-singapore-performance-analysis`
   - Wide search: `2025-singapore-performance-analysis`, `singapore-turn-02`, `singapore-turn-14`, `singapore-turn-07`, `singapore-turn-18`
4. In which city was Andrea Kimi Antonelli born?
   - First try: `2025-driver-profile-andrea-kimi-antonelli`
   - Wide search: `2025-driver-profile-andrea-kimi-antonelli`, `2025-singapore-tyre-strategy-andrea-kimi-antonelli`, `2025-driver-profile-george-russell`, `2025-team-profile-mercedes`, `2025-singapore-race-report`
5. Who was the team principal of Haas in 2024?
   - First try: `2024-team-profile-haas`
   - Wide search: `2025-team-profile-haas`, `2023-team-profile-haas`, `2024-team-profile-haas`, `2024-car-spec-haas`, `2023-car-spec-haas`
6. What major upgrade did the McLaren car get during the 2024 season?
   - First try: `2024-car-spec-mclaren`
   - Wide search: `2024-car-spec-mclaren`, `2023-car-spec-mclaren`, `2025-car-spec-mclaren`, `2023-team-profile-mclaren`, `2024-team-profile-mclaren`
7. How fast do drivers go through the Portier corner in Monaco?
   - First try: `monaco-turn-08`, `monaco-turn-07`, `monaco-turn-13`, `monaco-turn-10`, `monaco-turn-01`
   - Wide search: `monaco-turn-08`, `monaco-turn-07`, `2024-monaco-performance-analysis`, `monaco-turn-13`, `monaco-turn-10`
8. How hot and humid was it at the 2025 Singapore Grand Prix?
   - First try: `2025-singapore-weather`
   - Wide search: `2025-singapore-weather`, `circuit-singapore`, `2023-miami-weather`, `2025-singapore-race-report`, `2025-singapore-pit-stops`
9. How many pit stops were there in total at the 2023 Miami Grand Prix?
   - First try: `2023-miami-pit-stops`
   - Wide search: `2023-miami-pit-stops`, `2025-singapore-pit-stops`, `2024-monaco-pit-stops`, `2023-miami-race-report`, `2023-miami-tyre-strategy-sergio-perez`
10. What was the pole position time at the 2024 Monaco Grand Prix?
   - First try: `2024-monaco-qualifying`
   - Wide search: `2024-monaco-qualifying`, `2024-monaco-race-report`, `2024-monaco-performance-analysis`, `2023-miami-qualifying`, `2024-monaco-pit-stops`
11. Какой состав шин использовал Макс Ферстаппен на Гран-при Майами 2023 года?
   - First try: `2023-miami-tyre-strategy-max-verstappen`
   - Wide search: `2023-miami-tyre-strategy-max-verstappen`, `2024-monaco-tyre-strategy-max-verstappen`, `2023-miami-tyre-strategy-sergio-perez`, `2025-singapore-tyre-strategy-max-verstappen`, `2023-car-spec-red-bull-racing`
12. Какая команда лидировала в общем зачёте 2024 года на момент Гран-при Монако?
   - First try: `2024-monaco-standings`
   - Wide search: `2024-monaco-standings`, `2024-monaco-race-report`, `2024-monaco-qualifying`, `2023-miami-standings`, `2024-monaco-pit-stops`
13. В каком повороте гонщики Формулы-1 теряют больше всего времени на Гран-при Сингапура 2025 года?
   - First try: `2025-singapore-performance-analysis`
   - Wide search: `2025-singapore-performance-analysis`, `2025-singapore-pit-stops`, `singapore-turn-14`, `singapore-turn-02`, `singapore-turn-07`
14. В каком городе родился Андреа Кими Антонелли?
   - First try: `2025-driver-profile-andrea-kimi-antonelli`
   - Wide search: `2025-driver-profile-andrea-kimi-antonelli`, `2025-driver-profile-george-russell`, `2025-singapore-tyre-strategy-andrea-kimi-antonelli`, `2025-driver-profile-fernando-alonso`, `2024-driver-profile-fernando-alonso`
15. Кто был руководителем команды Хаас в 2024 году?
   - First try: `2024-team-profile-haas`
   - Wide search: `2024-team-profile-haas`, `2023-team-profile-haas`, `2025-team-profile-haas`, `2024-car-spec-haas`, `2023-car-spec-haas`
16. Какое крупное обновление получила машина Макларен по ходу сезона 2024 года?
   - First try: `2024-car-spec-mclaren`
   - Wide search: `2024-car-spec-mclaren`, `2023-car-spec-mclaren`, `2025-car-spec-mclaren`, `2023-team-profile-mclaren`, `2024-car-spec-mercedes`
17. С какой скоростью гонщики проходят поворот Портье в Монако?
   - First try: `monaco-turn-08`, `monaco-turn-07`, `monaco-turn-16`, `monaco-turn-13`, `monaco-turn-01`
   - Wide search: `monaco-turn-08`, `monaco-turn-07`, `monaco-turn-16`, `monaco-turn-13`, `monaco-turn-01`
18. Насколько жарко и влажно было на Гран-при Сингапура 2025 года?
   - First try: `2025-singapore-weather`
   - Wide search: `2025-singapore-weather`, `circuit-singapore`, `2025-singapore-pit-stops`, `2023-miami-weather`, `2025-singapore-race-report`
19. Сколько всего пит-стопов было на Гран-при Майами 2023 года?
   - First try: `2023-miami-pit-stops`
   - Wide search: `2023-miami-pit-stops`, `2024-monaco-pit-stops`, `2025-singapore-pit-stops`, `2023-miami-standings`, `2023-miami-race-report`
20. С каким временем был завоёван поул на Гран-при Монако 2024 года?
   - First try: `2024-monaco-qualifying`
   - Wide search: `2024-monaco-weather`, `2024-monaco-pit-stops`, `2024-monaco-qualifying`, `2024-monaco-performance-analysis`, `2024-monaco-race-report`
