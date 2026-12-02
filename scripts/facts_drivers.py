"""Driver facts used to render driver_profile documents (synthetic dataset, Phase A)."""

# name -> static bio facts
DRIVERS = {
    "Max Verstappen": dict(
        nationality="Dutch", country="Netherlands", born="1997 in Hasselt, Belgium", debut="2015 with Toro Rosso",
        career="He became the youngest Grand Prix winner in history at the 2016 Spanish Grand Prix and won world titles in 2021, 2022, 2023 and 2024.",
        style="very late braking, exceptional car control on corner entry, and an aggressive but calculated approach to wheel-to-wheel racing; he is especially strong in changing or wet conditions."),
    "Sergio Pérez": dict(
        nationality="Mexican", country="Mexico", born="1990 in Guadalajara, Mexico", debut="2011 with Sauber",
        career="He took his first win at the 2020 Sakhir Grand Prix with Racing Point before joining Red Bull Racing in 2021.",
        style="excellent tyre management over long stints and strong race pace on street circuits, with qualifying often his weaker area."),
    "Lewis Hamilton": dict(
        nationality="British", country="United Kingdom", born="1985 in Stevenage, England", debut="2007 with McLaren",
        career="He is a seven-time world champion (2008, 2014, 2015, 2017, 2018, 2019, 2020) and holds the record for the most Grand Prix wins and pole positions.",
        style="smooth, precise inputs, outstanding tyre preservation and wet-weather skill, combined with strong racecraft in the closing laps."),
    "George Russell": dict(
        nationality="British", country="United Kingdom", born="1998 in King's Lynn, England", debut="2019 with Williams",
        career="After three seasons at Williams he joined Mercedes in 2022 and won his first Grand Prix in Brazil that year.",
        style="strong one-lap pace, precise and analytical driving, and good consistency on high-speed circuits."),
    "Charles Leclerc": dict(
        nationality="Monegasque", country="Monaco", born="1997 in Monte Carlo, Monaco", debut="2018 with Sauber",
        career="He joined Ferrari in 2019, won at Spa and Monza in his first Ferrari season, and is one of the most prolific pole-sitters of his generation.",
        style="outstanding qualifying speed, aggressive rotation of the car on corner entry, and bravery at high-speed corners."),
    "Carlos Sainz": dict(
        nationality="Spanish", country="Spain", born="1994 in Madrid, Spain", debut="2015 with Toro Rosso",
        career="He raced for Toro Rosso, Renault, McLaren and Ferrari, winning for Ferrari at Silverstone 2022, Singapore 2023 and Australia 2024, before moving to Williams in 2025.",
        style="methodical and consistent, with strong strategic awareness and solid tyre management."),
    "Lando Norris": dict(
        nationality="British", country="United Kingdom", born="1999 in Bristol, England", debut="2019 with McLaren",
        career="He has driven his whole Formula 1 career for McLaren, took his first win at the 2024 Miami Grand Prix and became world champion in 2025.",
        style="very fast in high-speed corners, smooth on the brakes, and strong over a single lap."),
    "Oscar Piastri": dict(
        nationality="Australian", country="Australia", born="2001 in Melbourne, Australia", debut="2023 with McLaren",
        career="He won the Formula 3 and Formula 2 titles in consecutive years before joining McLaren, and won his first Grand Prix in Hungary in 2024.",
        style="calm and consistent, with very few mistakes, mature tyre management and composure under pressure."),
    "Fernando Alonso": dict(
        nationality="Spanish", country="Spain", born="1981 in Oviedo, Spain", debut="2001 with Minardi",
        career="He is a two-time world champion (2005, 2006) with Renault and the most experienced driver in Formula 1 history by race starts.",
        style="superb racecraft, defensive skill, adaptability to any car, and an ability to extract maximum performance in the race."),
    "Lance Stroll": dict(
        nationality="Canadian", country="Canada", born="1998 in Montreal, Canada", debut="2017 with Williams",
        career="He took a podium in his rookie season and a pole position in Turkey in 2020, and has raced for Racing Point and Aston Martin since 2019.",
        style="strong race starts and good results in mixed or wet conditions."),
    "Esteban Ocon": dict(
        nationality="French", country="France", born="1996 in Évreux, France", debut="2016 with Manor",
        career="He won the 2021 Hungarian Grand Prix for Alpine, raced for Alpine until 2024 and moved to Haas in 2025.",
        style="tough wheel-to-wheel defending and consistent race execution."),
    "Pierre Gasly": dict(
        nationality="French", country="France", born="1996 in Rouen, France", debut="2017 with Toro Rosso",
        career="He won the 2020 Italian Grand Prix for AlphaTauri and joined Alpine in 2023.",
        style="strong qualifying performance and good speed on fast, flowing circuits."),
    "Alexander Albon": dict(
        nationality="Thai", country="Thailand", born="1996 in London, England", debut="2019 with Toro Rosso",
        career="He raced for Red Bull Racing in 2019-2020 and has been the team leader at Williams since 2022.",
        style="excellent tyre management that lets him run long first stints and convert limited car performance into points."),
    "Logan Sargeant": dict(
        nationality="American", country="USA", born="2000 in Fort Lauderdale, USA", debut="2023 with Williams",
        career="He was the first full-time American driver in Formula 1 since 2007 and scored his first point at the 2023 United States Grand Prix.",
        style="still developing; quick in high-speed sections but prone to mistakes under pressure."),
    "Yuki Tsunoda": dict(
        nationality="Japanese", country="Japan", born="2000 in Sagamihara, Japan", debut="2021 with AlphaTauri",
        career="He spent four seasons with AlphaTauri/RB before being promoted to Red Bull Racing early in 2025.",
        style="aggressive and fast over a single lap, with improving race management."),
    "Nyck de Vries": dict(
        nationality="Dutch", country="Netherlands", born="1995 in Sneek, Netherlands", debut="2022 as a stand-in for Williams at Monza",
        career="He was 2019 Formula 2 champion and 2020-21 Formula E champion, and scored points on his Formula 1 debut at Monza in 2022.",
        style="experienced and technically minded, but struggled to adapt to the AlphaTauri AT04."),
    "Valtteri Bottas": dict(
        nationality="Finnish", country="Finland", born="1989 in Nastola, Finland", debut="2013 with Williams",
        career="He won ten Grands Prix with Mercedes between 2017 and 2021 before leading the Alfa Romeo / Sauber team from 2022 to 2024.",
        style="very strong one-lap pace and precise, technical driving."),
    "Zhou Guanyu": dict(
        nationality="Chinese", country="China", born="1999 in Shanghai, China", debut="2022 with Alfa Romeo",
        career="He is the first Chinese driver to race full-time in Formula 1 and scored points on his debut in Bahrain 2022.",
        style="smooth and steady, with good tyre care."),
    "Kevin Magnussen": dict(
        nationality="Danish", country="Denmark", born="1992 in Roskilde, Denmark", debut="2014 with McLaren",
        career="He finished on the podium on his debut in Australia 2014 and took Haas's first pole position in Brazil 2022.",
        style="very aggressive wheel-to-wheel racing and strong defending."),
    "Nico Hülkenberg": dict(
        nationality="German", country="Germany", born="1987 in Emmerich, Germany", debut="2010 with Williams",
        career="He took pole in Brazil in 2010 and finally scored his first podium at the 2025 British Grand Prix with Kick Sauber.",
        style="strong qualifying and experienced, consistent racing."),
    "Daniel Ricciardo": dict(
        nationality="Australian", country="Australia", born="1989 in Perth, Australia", debut="2011 with HRT",
        career="He won eight Grands Prix with Red Bull Racing and McLaren and raced for AlphaTauri/RB in 2023-2024.",
        style="famous for late-braking overtakes and a calm, confident approach."),
    "Andrea Kimi Antonelli": dict(
        nationality="Italian", country="Italy", born="2006 in Bologna, Italy", debut="2025 with Mercedes",
        career="He skipped Formula 3 and raced one season in Formula 2 before replacing Lewis Hamilton at Mercedes.",
        style="fast and adaptable, still learning race management."),
    "Isack Hadjar": dict(
        nationality="French", country="France", born="2004 in Paris, France", debut="2025 with Racing Bulls",
        career="He was runner-up in Formula 2 in 2024 and scored his first podium at the 2025 Dutch Grand Prix.",
        style="committed and quick over one lap."),
    "Liam Lawson": dict(
        nationality="New Zealander", country="New Zealand", born="2002 in Hastings, New Zealand", debut="2023 as a stand-in for AlphaTauri",
        career="He started 2025 at Red Bull Racing but was moved back to Racing Bulls after two rounds.",
        style="aggressive racer, strong in wheel-to-wheel battles."),
    "Gabriel Bortoleto": dict(
        nationality="Brazilian", country="Brazil", born="2004 in São Paulo, Brazil", debut="2025 with Kick Sauber",
        career="He won the Formula 3 title in 2023 and the Formula 2 title in 2024.",
        style="mature racecraft and consistent pace."),
    "Oliver Bearman": dict(
        nationality="British", country="United Kingdom", born="2005 in Chelmsford, England", debut="2024 as a stand-in for Ferrari in Saudi Arabia",
        career="He scored points on his debut for Ferrari and became a full-time Haas driver in 2025.",
        style="confident overtaker with good tyre management."),
    "Franco Colapinto": dict(
        nationality="Argentine", country="Argentina", born="2003 in Pilar, Argentina", debut="2024 with Williams",
        career="He replaced Logan Sargeant at Williams in 2024 and joined Alpine from round 7 of 2025, replacing Jack Doohan.",
        style="bold and quick, still building experience."),
}

# (season, driver, team, teammate, final championship position, points, season note)
SEASON_ENTRIES = [
    # 2023 (line-up at the 2023 Miami Grand Prix)
    (2023, "Max Verstappen", "Red Bull Racing", "Sergio Pérez", 1, 575, "He dominated the season, winning a record 19 of 22 races."),
    (2023, "Sergio Pérez", "Red Bull Racing", "Max Verstappen", 2, 285, "He won in Saudi Arabia and Azerbaijan and secured a Red Bull one-two in the championship."),
    (2023, "Lewis Hamilton", "Mercedes", "George Russell", 3, 234, "He did not win a race but scored six podiums."),
    (2023, "George Russell", "Mercedes", "Lewis Hamilton", 8, 175, "He took a podium in Spain but had a difficult season with the W14."),
    (2023, "Charles Leclerc", "Ferrari", "Carlos Sainz", 5, 206, "He took several pole positions but no wins."),
    (2023, "Carlos Sainz", "Ferrari", "Charles Leclerc", 7, 200, "He won the Singapore Grand Prix, the only non-Red Bull win of the season."),
    (2023, "Lando Norris", "McLaren", "Oscar Piastri", 6, 205, "He scored seven second places after McLaren's mid-season upgrade."),
    (2023, "Oscar Piastri", "McLaren", "Lando Norris", 9, 97, "In his rookie season he won the Qatar sprint and took two podiums."),
    (2023, "Fernando Alonso", "Aston Martin", "Lance Stroll", 4, 206, "He scored eight podiums, mostly in Aston Martin's strong first half."),
    (2023, "Lance Stroll", "Aston Martin", "Fernando Alonso", 10, 74, "He raced the opening round despite wrist injuries from a cycling accident."),
    (2023, "Esteban Ocon", "Alpine", "Pierre Gasly", 12, 58, "He finished third at Monaco."),
    (2023, "Pierre Gasly", "Alpine", "Esteban Ocon", 11, 62, "He finished third at the Dutch Grand Prix."),
    (2023, "Alexander Albon", "Williams", "Logan Sargeant", 13, 27, "He scored almost all of Williams' points."),
    (2023, "Logan Sargeant", "Williams", "Alexander Albon", 21, 1, "He scored his only point at the United States Grand Prix."),
    (2023, "Yuki Tsunoda", "AlphaTauri", "Nyck de Vries", 17, 17, "He was AlphaTauri's main points scorer."),
    (2023, "Nyck de Vries", "AlphaTauri", "Yuki Tsunoda", 22, 0, "He was replaced by Daniel Ricciardo after the British Grand Prix."),
    (2023, "Valtteri Bottas", "Alfa Romeo", "Zhou Guanyu", 15, 10, "He scored in Bahrain and Qatar."),
    (2023, "Zhou Guanyu", "Alfa Romeo", "Valtteri Bottas", 18, 6, "He scored points in Australia and Qatar."),
    (2023, "Kevin Magnussen", "Haas", "Nico Hülkenberg", 19, 3, "He struggled with the VF-23's tyre degradation."),
    (2023, "Nico Hülkenberg", "Haas", "Kevin Magnussen", 16, 9, "He returned to full-time racing and often qualified well."),
    # 2024 (line-up at the 2024 Monaco Grand Prix)
    (2024, "Max Verstappen", "Red Bull Racing", "Sergio Pérez", 1, 437, "He won his fourth consecutive title with nine wins."),
    (2024, "Sergio Pérez", "Red Bull Racing", "Max Verstappen", 8, 152, "He scored podiums early on but faded and left the team after the season."),
    (2024, "Charles Leclerc", "Ferrari", "Carlos Sainz", 3, 356, "He won at Monaco, Monza and Austin."),
    (2024, "Carlos Sainz", "Ferrari", "Charles Leclerc", 5, 290, "He won in Australia and Mexico in his final Ferrari season."),
    (2024, "Lando Norris", "McLaren", "Oscar Piastri", 2, 374, "He won his first race in Miami and finished runner-up in the championship."),
    (2024, "Oscar Piastri", "McLaren", "Lando Norris", 4, 292, "He won in Hungary and Azerbaijan, helping McLaren to the constructors' title."),
    (2024, "Lewis Hamilton", "Mercedes", "George Russell", 7, 223, "He won at Silverstone and Spa in his final Mercedes season."),
    (2024, "George Russell", "Mercedes", "Lewis Hamilton", 6, 245, "He won in Austria and Las Vegas."),
    (2024, "Fernando Alonso", "Aston Martin", "Lance Stroll", 9, 70, "He scored regularly but Aston Martin fell back to the midfield."),
    (2024, "Lance Stroll", "Aston Martin", "Fernando Alonso", 13, 24, "He scored points mainly in the first half of the season."),
    (2024, "Yuki Tsunoda", "RB", "Daniel Ricciardo", 12, 30, "He was RB's most consistent points scorer."),
    (2024, "Daniel Ricciardo", "RB", "Yuki Tsunoda", 17, 12, "He was replaced by Liam Lawson after the Singapore Grand Prix."),
    (2024, "Nico Hülkenberg", "Haas", "Kevin Magnussen", 11, 41, "He was Haas's main points scorer and signed for Sauber for 2025."),
    (2024, "Kevin Magnussen", "Haas", "Nico Hülkenberg", 15, 16, "He served a race ban after collecting penalty points."),
    (2024, "Alexander Albon", "Williams", "Logan Sargeant", 16, 12, "He scored points in a difficult season for Williams."),
    (2024, "Logan Sargeant", "Williams", "Alexander Albon", 23, 0, "He was replaced by Franco Colapinto after the Dutch Grand Prix."),
    (2024, "Esteban Ocon", "Alpine", "Pierre Gasly", 14, 23, "He finished second in Brazil, his final season with Alpine."),
    (2024, "Pierre Gasly", "Alpine", "Esteban Ocon", 10, 42, "He finished third in Brazil."),
    (2024, "Valtteri Bottas", "Kick Sauber", "Zhou Guanyu", 22, 0, "He failed to score in Kick Sauber's difficult season."),
    (2024, "Zhou Guanyu", "Kick Sauber", "Valtteri Bottas", 20, 4, "He scored the team's only points in Qatar."),
    # 2025 (line-up at the 2025 Singapore Grand Prix)
    (2025, "Lando Norris", "McLaren", "Oscar Piastri", 1, 423, "He won the world championship by two points at the final race in Abu Dhabi."),
    (2025, "Oscar Piastri", "McLaren", "Lando Norris", 3, 410, "He led the championship for much of the season."),
    (2025, "Max Verstappen", "Red Bull Racing", "Yuki Tsunoda", 2, 421, "He made a strong late-season comeback and missed the title by two points."),
    (2025, "Yuki Tsunoda", "Red Bull Racing", "Max Verstappen", 17, 33, "He was promoted from Racing Bulls after two rounds."),
    (2025, "George Russell", "Mercedes", "Andrea Kimi Antonelli", 4, 319, "He won in Canada and Singapore."),
    (2025, "Andrea Kimi Antonelli", "Mercedes", "George Russell", 7, 150, "In his rookie season he took a podium in Canada."),
    (2025, "Charles Leclerc", "Ferrari", "Lewis Hamilton", 5, 242, "He scored several podiums but no wins."),
    (2025, "Lewis Hamilton", "Ferrari", "Charles Leclerc", 6, 156, "In his first Ferrari season he won the China sprint but had no Grand Prix podiums."),
    (2025, "Fernando Alonso", "Aston Martin", "Lance Stroll", 10, 56, "He scored regularly in the second half of the season."),
    (2025, "Lance Stroll", "Aston Martin", "Fernando Alonso", 16, 33, "He scored his best result in Australia."),
    (2025, "Pierre Gasly", "Alpine", "Franco Colapinto", 18, 22, "He scored almost all of Alpine's points in a difficult season."),
    (2025, "Franco Colapinto", "Alpine", "Pierre Gasly", 20, 0, "He replaced Jack Doohan from round 7."),
    (2025, "Alexander Albon", "Williams", "Carlos Sainz", 8, 73, "He scored regularly as Williams moved up to fifth in the constructors' championship."),
    (2025, "Carlos Sainz", "Williams", "Alexander Albon", 9, 64, "He finished third in Azerbaijan, Williams' first podium since 2021."),
    (2025, "Liam Lawson", "Racing Bulls", "Isack Hadjar", 14, 38, "He started the season at Red Bull Racing before moving back to Racing Bulls."),
    (2025, "Isack Hadjar", "Racing Bulls", "Liam Lawson", 12, 51, "He finished third at the Dutch Grand Prix in his rookie season."),
    (2025, "Nico Hülkenberg", "Kick Sauber", "Gabriel Bortoleto", 11, 51, "He scored his first career podium at the British Grand Prix."),
    (2025, "Gabriel Bortoleto", "Kick Sauber", "Nico Hülkenberg", 19, 19, "He scored his first points in his rookie season."),
    (2025, "Esteban Ocon", "Haas", "Oliver Bearman", 15, 38, "He joined Haas and scored solid points in his first season there."),
    (2025, "Oliver Bearman", "Haas", "Esteban Ocon", 13, 41, "He scored his best result, fourth, in Mexico."),
]
