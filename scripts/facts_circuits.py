"""Circuit and corner facts (synthetic dataset, Phase A)."""

CIRCUITS = {
    "Miami": dict(
        circuit="Miami International Autodrome", country="USA", seasons=[2022, 2023, 2024, 2025, 2026],
        length_km=5.412, laps=57, corners=19, drs_zones=3,
        description=(
            "The Miami International Autodrome is a temporary circuit built around the Hard Rock Stadium in Miami Gardens, Florida. "
            "It hosted its first Formula 1 race in 2022. The layout combines a fast, flowing first sector (Turns 4 to 8), "
            "a very slow and tight section under a highway overpass (Turns 11 to 16, including the narrow Turn 14-15 chicane), "
            "and a long back straight of about 1.2 km into the Turn 17 hairpin, which is the main overtaking spot. "
            "The track surface is smooth with low grip, and high track temperatures in May make rear-tyre overheating the key challenge. "
            "Off-line grip is very poor, so drivers who leave the racing line lose a lot of time."),
        layout_changes="The layout has stayed the same since 2022; the track was resurfaced before the 2023 race to fix the bumpy, slippery surface of 2022."),
    "Monaco": dict(
        circuit="Circuit de Monaco", country="Monaco", seasons=[2021, 2022, 2023, 2024, 2025, 2026],
        length_km=3.337, laps=78, corners=19, drs_zones=1,
        description=(
            "The Circuit de Monaco runs through the streets of Monte Carlo and La Condamine and is the shortest and slowest circuit on the calendar. "
            "It includes famous corners such as Sainte Dévote, Casino, the Grand Hotel Hairpin (the slowest corner in Formula 1, about 50 km/h), "
            "the tunnel, the Nouvelle Chicane, Tabac, the Swimming Pool complex and La Rascasse. "
            "Barriers line the whole track, so there is no margin for error, and overtaking is almost impossible: qualifying position "
            "usually decides the race. The single DRS zone on the start-finish straight is rarely effective. "
            "Teams run maximum downforce, and tyre degradation is very low, so most races are one-stop races and strategy revolves around safety cars and red flags."),
        layout_changes="The layout has not changed in this period. The 2020 race was cancelled because of the COVID-19 pandemic. From 2025 a rule required at least two pit stops in the Monaco race."),
    "Singapore": dict(
        circuit="Marina Bay Street Circuit", country="Singapore", seasons=[2023, 2024, 2025, 2026],
        length_km=4.940, laps=62, corners=19, drs_zones=4,
        description=(
            "The Marina Bay Street Circuit is a night street circuit in Singapore, run under floodlights. "
            "It is one of the most physically demanding races of the year because of heat (around 30 °C at night), very high humidity and a race close to the two-hour limit. "
            "The track has many 90-degree corners with heavy braking and traction zones, bumpy surfaces and walls close to the racing line, "
            "so safety cars are very likely. Traction out of slow corners and stability under braking are the key car characteristics. "
            "Tyre overheating, especially of the rear tyres, limits how hard drivers can push."),
        layout_changes=(
            "For 2023 the layout was changed: the four slow corners under the Bay Grandstand (former Turns 16 to 19) were removed and replaced by a straight, "
            "shortening the lap from 5.063 km with 23 corners to 4.940 km with 19 corners. The race was not held in 2020 and 2021 because of the pandemic."),
    ),
}

# (number, name or None, direction, apex speed km/h, gear, braking/approach, note)
CORNERS = {
    "Miami": [
        (1, None, "right", 110, 3, "Drivers brake from about 320 km/h at the end of the start-finish straight.",
         "It is the main lap-one incident zone and a secondary overtaking spot; a good exit is needed for the Turn 2-3 sequence."),
        (2, None, "left", 130, 3, "It follows directly after Turn 1 with only a short lift.",
         "Drivers often run wide here; the low-grip surface off the racing line costs time."),
        (3, None, "right", 150, 4, "It is a short braking zone after Turn 2.",
         "A good exit is important because it leads onto the fast run towards the esses."),
        (4, None, "left", 220, 6, "It is taken with only a lift.",
         "It starts the fast flowing esses where aerodynamic stability and high-speed balance gain time."),
        (5, None, "right", 240, 7, "It is taken nearly flat out.",
         "It is part of the esses; cars with strong high-speed downforce gain time here."),
        (6, None, "left", 250, 7, "It is taken flat out in qualifying.",
         "It continues the esses, where small steering corrections overheat the front tyres."),
        (7, None, "right", 220, 6, "It requires a short lift.",
         "It ends the fast section; drivers with understeer lose speed on exit."),
        (8, None, "left", 140, 4, "Drivers brake briefly from about 260 km/h.",
         "It leads onto a medium straight towards the slow section."),
        (9, None, "left", 190, 5, "It is a medium-speed corner taken with a lift.",
         "It is followed by Turn 10 as a quick change of direction."),
        (10, None, "right", 200, 5, "It is linked to Turn 9.",
         "Track limits are strictly policed at the exit."),
        (11, None, "left", 75, 2, "Drivers brake hard from about 300 km/h.",
         "It is a slow 90-degree corner onto a straight and an overtaking opportunity; traction is critical."),
        (12, None, "right", 120, 3, "It is a medium-slow corner after a short straight.",
         "It begins the twisty section under the highway overpass."),
        (13, None, "right", 110, 3, "It follows directly after Turn 12.",
         "The two right-handers form a long, tight arc where rear-tyre temperatures rise."),
        (14, None, "left", 70, 2, "Drivers brake sharply into the narrow chicane.",
         "The Turn 14-15 chicane is very tight and slow; it is the slowest point of the lap and where many drivers lose time through wheelspin and kerb strikes."),
        (15, None, "right", 70, 2, "It is the second part of the narrow chicane.",
         "Hitting the high kerb unsettles the car; a clean exit matters for the uphill run to Turn 16."),
        (16, None, "left", 150, 4, "It is a medium-speed corner before the back straight.",
         "Exit speed here decides the speed along the 1.2 km back straight."),
        (17, None, "left", 70, 2, "Drivers brake from about 330 km/h, the hardest braking zone of the lap.",
         "This hairpin at the end of the back straight is the main overtaking spot of the Miami circuit."),
        (18, None, "right", 240, 6, "It is taken flat out.",
         "It is a fast kink leading towards the final corner."),
        (19, None, "left", 230, 6, "It is taken with a light lift.",
         "It leads onto the start-finish straight; a good exit helps with DRS overtakes into Turn 1."),
    ],
    "Monaco": [
        (1, "Sainte Dévote", "right", 100, 2, "Drivers brake from about 290 km/h.",
         "It is the first corner and a classic place for lap-one contact; the exit leads uphill to Beau Rivage."),
        (2, "Beau Rivage", "left", 230, 7, "It is a flat-out uphill kink.",
         "It is the fastest part of the first sector and narrow, with barriers on both sides."),
        (3, "Massenet", "left", 130, 3, "Drivers brake lightly at the top of the hill.",
         "It is a long, blind left-hander leading directly into Casino Square."),
        (4, "Casino", "right", 110, 3, "It follows directly after Massenet.",
         "The bumpy, cambered surface makes the car twitchy; drivers often brush the barrier on exit."),
        (5, "Mirabeau Haute", "right", 70, 2, "Drivers brake hard downhill.",
         "It is a downhill braking zone where lock-ups are common."),
        (6, "Grand Hotel Hairpin", "left", 50, 1, "It is the slowest corner in Formula 1.",
         "Drivers use full steering lock; cars with a short wheelbase and good mechanical grip gain time here."),
        (7, "Mirabeau Bas", "right", 80, 2, "It is a short braking zone downhill.",
         "It is a tight right-hander leading to Portier."),
        (8, "Portier", "right", 85, 2, "It is a short braking zone.",
         "Exit speed here is critical because it leads into the tunnel and the fastest part of the lap."),
        (9, "Tunnel", "right", 260, 7, "It is taken flat out.",
         "It is a long right-hand curve in the tunnel where light conditions change suddenly."),
        (10, "Nouvelle Chicane", "left", 90, 2, "Drivers brake from about 290 km/h coming out of the tunnel.",
         "It is the most realistic overtaking spot in Monaco and a common place for lock-ups."),
        (11, "Nouvelle Chicane exit", "right", 100, 2, "It is the second part of the chicane.",
         "Cutting the chicane is penalised; the exit leads past the harbour to Tabac."),
        (12, "Tabac", "left", 170, 4, "Drivers brake briefly along the harbour.",
         "It is a fast, committed corner with the barrier very close on exit."),
        (13, "Swimming Pool entry (Louis Chiron)", "left", 220, 6, "Drivers make a small lift.",
         "It is the fastest corner of the lap; confidence and high-speed downforce gain a lot of time here."),
        (14, "Swimming Pool entry, second part", "right", 190, 5, "It follows directly after Turn 13.",
         "Together with Turn 13 it forms a fast chicane where qualifying lap time is won or lost."),
        (15, "Swimming Pool exit", "left", 100, 3, "Drivers brake sharply.",
         "It is the slower second chicane by the swimming pool; kerb use is critical."),
        (16, "Swimming Pool exit, second part", "right", 110, 3, "It follows directly after Turn 15.",
         "A clean exit leads onto the short run towards La Rascasse."),
        (17, "Rascasse approach", "left", 150, 4, "It is a gentle left-hand kink.",
         "It sets the car up for the tight La Rascasse right-hander."),
        (18, "La Rascasse", "right", 60, 1, "Drivers brake hard into a tight right-hander.",
         "It is a very slow corner around the restaurant of the same name; the pit entry is on the inside."),
        (19, "Anthony Noghès", "right", 70, 2, "It is a short braking zone after Rascasse.",
         "It is the final corner; a clean exit matters for the start-finish straight and the DRS zone."),
    ],
    "Singapore": [
        (1, None, "left", 120, 3, "Drivers brake from about 300 km/h at the end of the start-finish straight.",
         "It starts the Turn 1-2-3 complex, a common overtaking spot and the scene of many lap-one incidents."),
        (2, None, "right", 100, 3, "It follows Turn 1 directly.",
         "Drivers who run wide at Turn 1 often lose places here."),
        (3, None, "left", 70, 2, "Drivers brake hard into the hairpin.",
         "It is a slow hairpin; traction on exit is critical for the long run along Raffles Boulevard."),
        (4, None, "right", 140, 4, "It is a medium-speed corner.",
         "It is a slightly bumpy corner leading to the fast section towards Turn 5."),
        (5, None, "right", 290, 8, "It is taken flat out.",
         "It is a fast kink on Raffles Boulevard, the fastest part of the lap."),
        (6, None, "left", 260, 7, "It is taken flat out with a slight lift in race conditions.",
         "It is a fast kink before the heavy braking zone of Turn 7."),
        (7, "Memorial", "left", 110, 3, "Drivers brake from about 310 km/h, the hardest braking zone of the lap.",
         "It is the main overtaking spot of the circuit."),
        (8, None, "right", 110, 3, "It is a short braking zone after Turn 7.",
         "It is a slow 90-degree corner where traction is important."),
        (9, None, "left", 110, 3, "It is a short braking zone.",
         "It is another slow 90-degree corner; drivers often lock up here."),
        (10, None, "left", 150, 4, "Drivers brake briefly.",
         "This was the old Singapore Sling chicane; it is now a single flowing left-hander."),
        (11, None, "left", 130, 3, "It is a short braking zone before the Anderson Bridge.",
         "It is a narrow corner leading onto the bridge."),
        (12, None, "right", 140, 4, "It is taken on the narrow Anderson Bridge.",
         "There is very little room for error on the bridge."),
        (13, None, "left", 75, 2, "Drivers brake hard into the hairpin.",
         "It is a slow hairpin onto Esplanade Drive; a good exit is needed for the following straight."),
        (14, None, "left", 105, 3, "Drivers brake from about 300 km/h at the end of Esplanade Drive.",
         "It is a slow 90-degree left-hander with a bumpy braking zone and the widest spread of corner times between drivers; lock-ups and poor traction cost the most time here."),
        (15, None, "right", 140, 4, "It is a medium-speed corner.",
         "It leads into the section along the bay."),
        (16, None, "left", 150, 4, "It is a medium-speed corner by the bay.",
         "Since 2023 it leads onto the new straight that replaced the old slow section under the grandstand."),
        (17, None, "right", 200, 5, "It is taken with a lift.",
         "It is a fast corner onto the new straight added in 2023."),
        (18, None, "left", 110, 3, "Drivers brake from about 290 km/h.",
         "It is a newer overtaking opportunity created by the 2023 layout change."),
        (19, None, "right", 130, 3, "It is a short braking zone.",
         "It is the final corner; the exit leads onto the start-finish straight and the DRS zone."),
    ],
}
