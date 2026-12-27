"""Race facts for the three Phase A races (synthetic dataset).

Strategies are lists of (compound, first_lap, last_lap). A driver whose last stint ends before
the race distance retired (DNF). Lap 1 of a red-flagged race may be followed by a tyre change
under the red flag (stint starting on lap 2), which is not a timed pit stop.
"""

RACES = [
    dict(
        season=2023, round=5, grand_prix="Miami", date="7 May 2023", laps=57,
        compounds="Pirelli brought the C2 (Hard), C3 (Medium) and C4 (Soft) compounds",
        red_flag_lap=None,
        team_of={
            "Max Verstappen": "Red Bull Racing", "Sergio Pérez": "Red Bull Racing",
            "Fernando Alonso": "Aston Martin", "Lance Stroll": "Aston Martin",
            "George Russell": "Mercedes", "Lewis Hamilton": "Mercedes",
            "Carlos Sainz": "Ferrari", "Charles Leclerc": "Ferrari",
            "Pierre Gasly": "Alpine", "Esteban Ocon": "Alpine",
            "Kevin Magnussen": "Haas", "Nico Hülkenberg": "Haas",
            "Yuki Tsunoda": "AlphaTauri", "Nyck de Vries": "AlphaTauri",
            "Valtteri Bottas": "Alfa Romeo", "Zhou Guanyu": "Alfa Romeo",
            "Alexander Albon": "Williams", "Logan Sargeant": "Williams",
            "Lando Norris": "McLaren", "Oscar Piastri": "McLaren",
        },
        grid=["Sergio Pérez", "Fernando Alonso", "Carlos Sainz", "Kevin Magnussen", "Pierre Gasly",
              "George Russell", "Charles Leclerc", "Esteban Ocon", "Max Verstappen", "Valtteri Bottas",
              "Alexander Albon", "Zhou Guanyu", "Lewis Hamilton", "Nico Hülkenberg", "Yuki Tsunoda",
              "Logan Sargeant", "Lando Norris", "Lance Stroll", "Oscar Piastri", "Nyck de Vries"],
        result=["Max Verstappen", "Sergio Pérez", "Fernando Alonso", "George Russell", "Carlos Sainz",
                "Lewis Hamilton", "Charles Leclerc", "Pierre Gasly", "Esteban Ocon", "Kevin Magnussen",
                "Yuki Tsunoda", "Lance Stroll", "Valtteri Bottas", "Alexander Albon", "Nico Hülkenberg",
                "Zhou Guanyu", "Lando Norris", "Nyck de Vries", "Oscar Piastri", "Logan Sargeant"],
        strategies={
            "Max Verstappen": [("Hard", 1, 45), ("Medium", 46, 57)],
            "Sergio Pérez": [("Medium", 1, 20), ("Hard", 21, 57)],
            "Fernando Alonso": [("Medium", 1, 24), ("Hard", 25, 57)],
            "George Russell": [("Medium", 1, 22), ("Hard", 23, 57)],
            "Carlos Sainz": [("Medium", 1, 22), ("Hard", 23, 57)],
            "Lewis Hamilton": [("Hard", 1, 31), ("Medium", 32, 57)],
            "Charles Leclerc": [("Medium", 1, 26), ("Hard", 27, 57)],
            "Pierre Gasly": [("Medium", 1, 19), ("Hard", 20, 57)],
            "Esteban Ocon": [("Medium", 1, 21), ("Hard", 22, 57)],
            "Kevin Magnussen": [("Medium", 1, 18), ("Hard", 19, 57)],
            "Yuki Tsunoda": [("Hard", 1, 29), ("Medium", 30, 57)],
            "Lance Stroll": [("Hard", 1, 34), ("Medium", 35, 57)],
            "Valtteri Bottas": [("Medium", 1, 17), ("Hard", 18, 57)],
            "Alexander Albon": [("Medium", 1, 19), ("Hard", 20, 57)],
            "Nico Hülkenberg": [("Medium", 1, 16), ("Hard", 17, 57)],
            "Zhou Guanyu": [("Medium", 1, 18), ("Hard", 19, 57)],
            "Lando Norris": [("Hard", 1, 35), ("Medium", 36, 57)],
            "Nyck de Vries": [("Hard", 1, 28), ("Medium", 29, 57)],
            "Oscar Piastri": [("Hard", 1, 33), ("Medium", 34, 57)],
            "Logan Sargeant": [("Medium", 1, 15), ("Hard", 16, 57)],
        },
        strategy_notes={
            "Max Verstappen": "Starting ninth on the Hard tyre was the key to his win: he ran a long first stint, took the lead when Sergio Pérez pitted, and on fresher Mediums passed Pérez for the lead on lap 48.",
            "Sergio Pérez": "Starting from pole on Mediums, he pitted early for Hards and could not match Max Verstappen's pace on fresher tyres at the end.",
            "Lewis Hamilton": "His long first stint on Hards lifted him from 13th on the grid to sixth.",
        },
        pole_time="1:26.841",
        qualifying_text=(
            "Sergio Pérez took pole position for Red Bull Racing with a lap of 1:26.841, two tenths ahead of Fernando Alonso. "
            "Q3 ended early when Charles Leclerc crashed at Turn 7, bringing out a red flag. Max Verstappen had aborted his first Q3 lap after a mistake "
            "and could not improve, so he started ninth. Kevin Magnussen qualified a strong fourth for Haas. "
            "Lewis Hamilton was eliminated in Q2 in 13th, and both McLarens were knocked out in Q1."),
        weather_text=(
            "The 2023 Miami Grand Prix weekend was hot, sunny and humid. During the race the air temperature was about 28 °C and the track temperature around 48 °C. "
            "There was no rain at any point of the weekend. The high track temperature made rear-tyre overheating the main limitation, which is why the Hard tyre was the preferred race compound "
            "and why drivers starting on Hards could run long first stints. Wind was light and did not affect the cars much. "
            "Conditions were similar in practice and qualifying, and no session was affected by the weather."),
        incidents_text=(
            "The 2023 Miami Grand Prix was a clean race with no safety car, virtual safety car or red flag during the race itself. "
            "Carlos Sainz received a five-second time penalty for speeding in the pit lane, but he still finished fifth. "
            "In qualifying, Charles Leclerc crashed at Turn 7 in Q3, which caused a red flag and ended the session early, "
            "preventing several drivers, including Max Verstappen, from improving their times. All 20 cars finished the race. "
            "No driver received a grid penalty for the race, and there were no retirements caused by collisions or mechanical failures."),
        report_text=(
            "Max Verstappen won the 2023 Miami Grand Prix from ninth on the grid, ahead of his Red Bull Racing teammate Sergio Pérez, who started from pole. "
            "Fernando Alonso finished third for Aston Martin, his fourth podium in five races. "
            "Pérez led early on Medium tyres while Verstappen, on Hards, climbed through the field and took the lead when Pérez pitted on lap 20. "
            "Verstappen stayed out until lap 45, rejoined behind Pérez on fresher Mediums and passed him at Turn 1 on lap 48, winning by about 5.4 seconds. "
            "George Russell finished fourth ahead of Carlos Sainz, Lewis Hamilton and Charles Leclerc. "
            "The result extended Verstappen's lead in the Drivers' Championship to 14 points over Pérez. Verstappen also set the fastest lap."),
        performance_text=(
            "At the 2023 Miami Grand Prix, the slow section under the highway overpass decided most of the lap time differences. "
            "The narrow Turn 14-15 chicane was the slowest point of the lap and the place where drivers lost the most time: "
            "wheelspin on the exit and strikes on the high kerb cost up to 0.2 seconds per lap compared with the best drivers. "
            "The Turn 17 hairpin, after the hardest braking zone, was the second biggest source of time loss, especially for drivers with lock-ups. "
            "Red Bull Racing was fastest in all three sectors and particularly strong in the fast esses (Turns 4 to 8) thanks to its high-speed stability. "
            "Aston Martin was strong in the slow section, while Ferrari lost time through rear-tyre overheating in the final sector."),
        standings_drivers=[("Max Verstappen", 119), ("Sergio Pérez", 105), ("Fernando Alonso", 75), ("Lewis Hamilton", 56),
                           ("Carlos Sainz", 44), ("George Russell", 40), ("Charles Leclerc", 34), ("Lance Stroll", 27),
                           ("Lando Norris", 10), ("Pierre Gasly", 8)],
        standings_teams=[("Red Bull Racing", 224), ("Aston Martin", 102), ("Mercedes", 96), ("Ferrari", 78), ("McLaren", 14),
                         ("Alpine", 14), ("Haas", 8), ("Alfa Romeo", 6), ("Williams", 1), ("AlphaTauri", 1)],
    ),
    dict(
        season=2024, round=8, grand_prix="Monaco", date="26 May 2024", laps=78,
        compounds="Pirelli brought the C3 (Hard), C4 (Medium) and C5 (Soft) compounds, the softest of the range",
        red_flag_lap=1,
        team_of={
            "Charles Leclerc": "Ferrari", "Carlos Sainz": "Ferrari",
            "Oscar Piastri": "McLaren", "Lando Norris": "McLaren",
            "George Russell": "Mercedes", "Lewis Hamilton": "Mercedes",
            "Max Verstappen": "Red Bull Racing", "Sergio Pérez": "Red Bull Racing",
            "Yuki Tsunoda": "RB", "Daniel Ricciardo": "RB",
            "Alexander Albon": "Williams", "Logan Sargeant": "Williams",
            "Pierre Gasly": "Alpine", "Esteban Ocon": "Alpine",
            "Fernando Alonso": "Aston Martin", "Lance Stroll": "Aston Martin",
            "Valtteri Bottas": "Kick Sauber", "Zhou Guanyu": "Kick Sauber",
            "Nico Hülkenberg": "Haas", "Kevin Magnussen": "Haas",
        },
        grid=["Charles Leclerc", "Oscar Piastri", "Carlos Sainz", "Lando Norris", "George Russell",
              "Max Verstappen", "Lewis Hamilton", "Yuki Tsunoda", "Alexander Albon", "Pierre Gasly",
              "Esteban Ocon", "Daniel Ricciardo", "Fernando Alonso", "Lance Stroll", "Valtteri Bottas",
              "Logan Sargeant", "Zhou Guanyu", "Sergio Pérez", "Nico Hülkenberg", "Kevin Magnussen"],
        result=["Charles Leclerc", "Oscar Piastri", "Carlos Sainz", "Lando Norris", "George Russell",
                "Max Verstappen", "Lewis Hamilton", "Yuki Tsunoda", "Alexander Albon", "Pierre Gasly",
                "Fernando Alonso", "Daniel Ricciardo", "Valtteri Bottas", "Lance Stroll", "Logan Sargeant",
                "Zhou Guanyu"],
        dnf=["Esteban Ocon", "Sergio Pérez", "Kevin Magnussen", "Nico Hülkenberg"],
        strategies={
            "Charles Leclerc": [("Medium", 1, 1), ("Hard", 2, 78)],
            "Oscar Piastri": [("Medium", 1, 1), ("Hard", 2, 78)],
            "Carlos Sainz": [("Medium", 1, 1), ("Hard", 2, 78)],
            "Lando Norris": [("Medium", 1, 1), ("Hard", 2, 78)],
            "George Russell": [("Medium", 1, 1), ("Hard", 2, 78)],
            "Max Verstappen": [("Medium", 1, 1), ("Hard", 2, 52), ("Hard", 53, 78)],
            "Lewis Hamilton": [("Medium", 1, 1), ("Hard", 2, 50), ("Hard", 51, 78)],
            "Yuki Tsunoda": [("Medium", 1, 1), ("Hard", 2, 78)],
            "Alexander Albon": [("Medium", 1, 1), ("Hard", 2, 78)],
            "Pierre Gasly": [("Medium", 1, 1), ("Hard", 2, 78)],
            "Fernando Alonso": [("Hard", 1, 1), ("Medium", 2, 78)],
            "Daniel Ricciardo": [("Hard", 1, 1), ("Medium", 2, 78)],
            "Valtteri Bottas": [("Hard", 1, 1), ("Medium", 2, 55), ("Hard", 56, 78)],
            "Lance Stroll": [("Hard", 1, 1), ("Medium", 2, 48), ("Hard", 49, 78)],
            "Logan Sargeant": [("Hard", 1, 1), ("Medium", 2, 78)],
            "Zhou Guanyu": [("Hard", 1, 1), ("Medium", 2, 78)],
            "Esteban Ocon": [("Medium", 1, 1)],
            "Sergio Pérez": [("Hard", 1, 1)],
            "Kevin Magnussen": [("Hard", 1, 1)],
            "Nico Hülkenberg": [("Hard", 1, 1)],
        },
        strategy_notes={
            "Charles Leclerc": "The lap-one red flag allowed every driver to change tyres for free, so Leclerc switched from Mediums to Hards and managed them for 77 laps to the finish.",
            "Max Verstappen": "Unable to overtake, Red Bull Racing gave him a late free stop for fresh Hards without losing position.",
            "Lewis Hamilton": "His late stop for fresh Hards gave him the fastest lap of the race.",
            "Lance Stroll": "He made an unplanned stop after a puncture from contact with the wall.",
        },
        pole_time="1:10.270",
        qualifying_text=(
            "Charles Leclerc took pole position for his home race with a lap of 1:10.270, 0.154 seconds ahead of Oscar Piastri and 0.248 ahead of Carlos Sainz. "
            "Max Verstappen only qualified sixth after brushing the wall at the Swimming Pool on his final lap. "
            "Both Haas drivers were disqualified from qualifying because their rear-wing DRS flaps did not meet the regulations, so they started from the back. "
            "Sergio Pérez was eliminated in Q1 and started 18th."),
        weather_text=(
            "The 2024 Monaco Grand Prix took place in dry, partly cloudy conditions. During the race the air temperature was about 21 °C and the track temperature around 40 °C. "
            "Light rain had been forecast for the race but did not arrive. The mild temperatures and the very low tyre degradation of the Monaco street circuit "
            "meant drivers could run the Hard tyre for almost the entire race distance. The weather was stable across the weekend, with all sessions running in the dry. "
            "Wind was light throughout Sunday and had no noticeable effect on the cars."),
        incidents_text=(
            "On the first lap of the 2024 Monaco Grand Prix, Kevin Magnussen tried to pass Sergio Pérez on the run up to Beau Rivage and the two collided; "
            "Nico Hülkenberg was also caught up in the crash. All three retired and the race was stopped with a red flag. "
            "At Portier, Esteban Ocon hit his Alpine teammate Pierre Gasly; Ocon retired and received a five-place grid penalty for the next race, while Gasly continued. "
            "Carlos Sainz picked up a puncture in contact with Oscar Piastri at Massenet but kept third place because the red flag came out. "
            "The race restarted with a standing start and ran to the finish without further safety cars."),
        report_text=(
            "Charles Leclerc won the 2024 Monaco Grand Prix from pole position, his first win at his home race and Ferrari's first Monaco win since 2017. "
            "Oscar Piastri finished second for McLaren and Carlos Sainz third, with Lando Norris fourth, George Russell fifth and Max Verstappen sixth. "
            "A big crash on the opening lap involving Sergio Pérez, Kevin Magnussen and Nico Hülkenberg brought out a red flag. "
            "Because teams were allowed to change tyres under the red flag, almost the whole field fitted Hard tyres and ran to the end without stopping. "
            "The top ten finished in the same order as they started, and the drivers managed their pace for most of the race. "
            "Despite finishing sixth, Max Verstappen kept the championship lead, and Red Bull Racing stayed ahead of Ferrari in the constructors' standings."),
        performance_text=(
            "At the 2024 Monaco Grand Prix, the fast Swimming Pool chicane (Turns 13 and 14) was the corner complex with the largest time differences between drivers in qualifying: "
            "confident drivers carried around 10 km/h more speed through it. "
            "In the race, the slow Grand Hotel Hairpin (Turn 6) and La Rascasse (Turn 18) cost the most time for cars lacking low-speed mechanical grip, such as the Red Bull RB20. "
            "Ferrari's SF-24 was strongest in the slow corners of sector 2, which helped Charles Leclerc to pole. "
            "Because drivers were managing their Hard tyres and pace from the restart, lap times in the race were often several seconds slower than the cars' potential."),
        standings_drivers=[("Max Verstappen", 169), ("Charles Leclerc", 138), ("Lando Norris", 113), ("Carlos Sainz", 108),
                           ("Sergio Pérez", 107), ("Oscar Piastri", 71), ("George Russell", 54), ("Lewis Hamilton", 42),
                           ("Yuki Tsunoda", 19), ("Fernando Alonso", 33)],
        standings_teams=[("Red Bull Racing", 276), ("Ferrari", 252), ("McLaren", 184), ("Mercedes", 96), ("Aston Martin", 44),
                         ("RB", 24), ("Haas", 7), ("Alpine", 2), ("Williams", 2), ("Kick Sauber", 0)],
    ),
    dict(
        season=2025, round=18, grand_prix="Singapore", date="5 October 2025", laps=62,
        compounds="Pirelli brought the C3 (Hard), C4 (Medium) and C5 (Soft) compounds",
        red_flag_lap=None,
        team_of={
            "George Russell": "Mercedes", "Andrea Kimi Antonelli": "Mercedes",
            "Max Verstappen": "Red Bull Racing", "Yuki Tsunoda": "Red Bull Racing",
            "Lando Norris": "McLaren", "Oscar Piastri": "McLaren",
            "Charles Leclerc": "Ferrari", "Lewis Hamilton": "Ferrari",
            "Fernando Alonso": "Aston Martin", "Lance Stroll": "Aston Martin",
            "Oliver Bearman": "Haas", "Esteban Ocon": "Haas",
            "Carlos Sainz": "Williams", "Alexander Albon": "Williams",
            "Isack Hadjar": "Racing Bulls", "Liam Lawson": "Racing Bulls",
            "Gabriel Bortoleto": "Kick Sauber", "Nico Hülkenberg": "Kick Sauber",
            "Pierre Gasly": "Alpine", "Franco Colapinto": "Alpine",
        },
        grid=["George Russell", "Max Verstappen", "Oscar Piastri", "Andrea Kimi Antonelli", "Lando Norris",
              "Lewis Hamilton", "Charles Leclerc", "Isack Hadjar", "Oliver Bearman", "Fernando Alonso",
              "Carlos Sainz", "Nico Hülkenberg", "Liam Lawson", "Gabriel Bortoleto", "Yuki Tsunoda",
              "Franco Colapinto", "Esteban Ocon", "Lance Stroll", "Alexander Albon", "Pierre Gasly"],
        result=["George Russell", "Max Verstappen", "Lando Norris", "Oscar Piastri", "Andrea Kimi Antonelli",
                "Charles Leclerc", "Fernando Alonso", "Lewis Hamilton", "Oliver Bearman", "Carlos Sainz",
                "Isack Hadjar", "Yuki Tsunoda", "Lance Stroll", "Alexander Albon", "Liam Lawson",
                "Gabriel Bortoleto", "Esteban Ocon", "Nico Hülkenberg", "Pierre Gasly", "Franco Colapinto"],
        strategies={
            "George Russell": [("Medium", 1, 34), ("Hard", 35, 62)],
            "Max Verstappen": [("Soft", 1, 18), ("Hard", 19, 62)],
            "Lando Norris": [("Medium", 1, 28), ("Hard", 29, 62)],
            "Oscar Piastri": [("Medium", 1, 30), ("Hard", 31, 62)],
            "Andrea Kimi Antonelli": [("Medium", 1, 33), ("Hard", 34, 62)],
            "Charles Leclerc": [("Medium", 1, 31), ("Hard", 32, 62)],
            "Fernando Alonso": [("Medium", 1, 29), ("Hard", 30, 62)],
            "Lewis Hamilton": [("Medium", 1, 33), ("Hard", 34, 62)],
            "Oliver Bearman": [("Medium", 1, 28), ("Hard", 29, 62)],
            "Carlos Sainz": [("Hard", 1, 36), ("Medium", 37, 62)],
            "Isack Hadjar": [("Medium", 1, 25), ("Hard", 26, 62)],
            "Yuki Tsunoda": [("Hard", 1, 38), ("Medium", 39, 62)],
            "Lance Stroll": [("Hard", 1, 40), ("Medium", 41, 62)],
            "Alexander Albon": [("Hard", 1, 41), ("Medium", 42, 62)],
            "Liam Lawson": [("Medium", 1, 24), ("Hard", 25, 62)],
            "Gabriel Bortoleto": [("Hard", 1, 39), ("Medium", 40, 62)],
            "Esteban Ocon": [("Hard", 1, 35), ("Medium", 36, 62)],
            "Nico Hülkenberg": [("Medium", 1, 20), ("Hard", 21, 62)],
            "Pierre Gasly": [("Hard", 1, 37), ("Soft", 38, 62)],
            "Franco Colapinto": [("Hard", 1, 30), ("Medium", 31, 62)],
        },
        strategy_notes={
            "George Russell": "He controlled the race from pole on Mediums and switched to Hards for a comfortable second stint.",
            "Max Verstappen": "Red Bull Racing gambled on the Soft tyre for the start, hoping to attack at Turn 1, but he could not pass Russell and stopped early for Hards.",
            "Lewis Hamilton": "He suffered brake problems late in the race, which cost him positions and led to a penalty.",
        },
        pole_time="1:29.158",
        qualifying_text=(
            "George Russell took pole position for Mercedes with a lap of 1:29.158, 0.182 seconds ahead of Max Verstappen. "
            "Oscar Piastri was third and rookie Andrea Kimi Antonelli fourth, with Lando Norris only fifth after mistakes at Turn 14 on his final run. "
            "Both Ferraris locked out the fourth row behind them in sixth and seventh. "
            "Several drivers were caught out by the evening track evolution, and Pierre Gasly and Alexander Albon were eliminated in Q1."),
        weather_text=(
            "The 2025 Singapore Grand Prix was a hot and very humid night race. At the start the air temperature was about 30 °C, the track temperature around 36 °C, "
            "and relative humidity close to 75%. Rain was forecast before the race and a few drops fell during the formation lap, but the race stayed dry. "
            "Heat and humidity made the race extremely demanding for drivers, and the FIA declared a heat hazard, so the driver cooling kit was available. "
            "Rear-tyre overheating in traction zones was the main limitation on pace."),
        incidents_text=(
            "On the first lap of the 2025 Singapore Grand Prix, Lando Norris passed his McLaren teammate Oscar Piastri at Turn 3, with light contact between the two cars; "
            "the stewards took no action, but Piastri complained over the radio. "
            "Late in the race Lewis Hamilton suffered a brake problem and went off the track; he received a five-second time penalty for leaving the track and gaining an advantage, "
            "which dropped him from seventh to eighth. There was no safety car or red flag in the race. McLaren clinched the 2025 constructors' championship at this race."),
        report_text=(
            "George Russell won the 2025 Singapore Grand Prix from pole position for Mercedes, his second win of the season, ahead of Max Verstappen and Lando Norris. "
            "Oscar Piastri finished fourth after losing a place to Norris at the start, and Andrea Kimi Antonelli was fifth. "
            "Russell controlled the race from the front, managing his tyres in the heat while Verstappen, who started on Soft tyres, could not challenge him. "
            "Charles Leclerc finished sixth, Fernando Alonso seventh and Lewis Hamilton eighth after a late brake problem and a five-second penalty. "
            "With this result McLaren clinched its second consecutive constructors' championship, while Piastri's lead over Norris in the drivers' championship shrank to 22 points."),
        performance_text=(
            "At the 2025 Singapore Grand Prix, Turn 14 was the corner where Formula 1 drivers lost the most time. "
            "It is a slow 90-degree left-hander at the end of Esplanade Drive, approached at about 300 km/h with a bumpy braking zone. "
            "In the race the gap between the best and worst drivers through Turn 14 averaged about 0.3 seconds per lap, the largest of any corner, "
            "because lock-ups on the bumps and rear-tyre overheating on the exit punished every small mistake; Lando Norris lost his pole chances there in qualifying. "
            "The Turn 3 hairpin and the Turn 7 Memorial braking zone were the next biggest sources of time loss. "
            "Mercedes was fastest in the traction-limited final sector, which was the key to George Russell's win, while Red Bull Racing was quickest on the straights."),
        standings_drivers=[("Oscar Piastri", 336), ("Lando Norris", 314), ("Max Verstappen", 273), ("George Russell", 237),
                           ("Charles Leclerc", 173), ("Lewis Hamilton", 125), ("Andrea Kimi Antonelli", 88), ("Alexander Albon", 70),
                           ("Isack Hadjar", 39), ("Nico Hülkenberg", 37)],
        standings_teams=[("McLaren", 650), ("Mercedes", 325), ("Ferrari", 298), ("Red Bull Racing", 290), ("Williams", 102),
                         ("Racing Bulls", 72), ("Aston Martin", 68), ("Kick Sauber", 55), ("Haas", 46), ("Alpine", 20)],
    ),
]
