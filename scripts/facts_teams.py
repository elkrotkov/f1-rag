"""Team, car and regulation facts (synthetic dataset, Phase A)."""

# team -> static facts
TEAMS = {
    "Red Bull Racing": dict(base="Milton Keynes, United Kingdom", country="United Kingdom"),
    "Mercedes": dict(base="Brackley, United Kingdom", country="United Kingdom"),
    "Ferrari": dict(base="Maranello, Italy", country="Italy"),
    "McLaren": dict(base="Woking, United Kingdom", country="United Kingdom"),
    "Aston Martin": dict(base="Silverstone, United Kingdom", country="United Kingdom"),
    "Alpine": dict(base="Enstone, United Kingdom (chassis) and Viry-Châtillon, France (power unit)", country="France"),
    "Williams": dict(base="Grove, United Kingdom", country="United Kingdom"),
    "AlphaTauri": dict(base="Faenza, Italy", country="Italy"),
    "RB": dict(base="Faenza, Italy", country="Italy"),
    "Racing Bulls": dict(base="Faenza, Italy", country="Italy"),
    "Alfa Romeo": dict(base="Hinwil, Switzerland", country="Switzerland"),
    "Kick Sauber": dict(base="Hinwil, Switzerland", country="Switzerland"),
    "Haas": dict(base="Kannapolis, USA, with operations in Banbury, United Kingdom and Maranello, Italy", country="USA"),
}

MIN_WEIGHT = {2023: 798, 2024: 798, 2025: 800}

# (season, team, principal, engine, chassis, drivers, constructors pos, points, season summary, aero concept, upgrades)
TEAM_SEASONS = [
    # 2023
    (2023, "Red Bull Racing", "Christian Horner", "Honda RBPT", "RB19", ["Max Verstappen", "Sergio Pérez"], 1, 860,
     "Red Bull Racing produced one of the most dominant seasons in history, winning 21 of 22 races.",
     "a downwashing sidepod concept with an extremely efficient floor that generated stable ground-effect downforce and a very powerful DRS effect",
     "a steady stream of small floor and sidepod refinements rather than major changes"),
    (2023, "Mercedes", "Toto Wolff", "Mercedes", "W14", ["Lewis Hamilton", "George Russell"], 2, 409,
     "Mercedes finished second without a win after abandoning its zero-sidepod concept mid-season.",
     "it started with the minimal 'zero-pod' sidepods and switched to conventional downwashing sidepods from Monaco",
     "a major Monaco upgrade with new sidepods, floor and front suspension"),
    (2023, "Ferrari", "Frédéric Vasseur", "Ferrari", "SF-23", ["Charles Leclerc", "Carlos Sainz"], 3, 406,
     "Ferrari finished third with one win, in Singapore, in Frédéric Vasseur's first year as team principal.",
     "an evolution of the 'bathtub' sidepod concept that was quick in qualifying but hard on tyres",
     "a Spanish Grand Prix upgrade moving to downwash sidepods"),
    (2023, "McLaren", "Andrea Stella", "Mercedes", "MCL60", ["Lando Norris", "Oscar Piastri"], 4, 302,
     "McLaren started slowly but became the second-fastest team after a mid-season upgrade.",
     "a car that was redesigned during the season towards the Red Bull-style downwash sidepods",
     "a major Austrian Grand Prix upgrade (new sidepods, floor and engine cover) followed by more parts in Singapore"),
    (2023, "Aston Martin", "Mike Krack", "Mercedes", "AMR23", ["Fernando Alonso", "Lance Stroll"], 5, 280,
     "Aston Martin was the surprise of the early season, with Fernando Alonso scoring six podiums in the first eight races.",
     "a downwash sidepod concept with a strong low-speed performance and good tyre life",
     "upgrades that did not keep pace with rivals in the second half of the season"),
    (2023, "Alpine", "Otmar Szafnauer, replaced by Bruno Famin in July", "Renault", "A523", ["Esteban Ocon", "Pierre Gasly"], 6, 120,
     "Alpine scored two podiums but slipped back in the midfield amid management changes.",
     "a conventional downwash concept with a relatively weak power unit",
     "a Canadian Grand Prix floor upgrade"),
    (2023, "Williams", "James Vowles", "Mercedes", "FW45", ["Alexander Albon", "Logan Sargeant"], 7, 28,
     "Williams improved to seventh in James Vowles's first season in charge.",
     "a low-drag car that was very fast on the straights",
     "a significant British Grand Prix upgrade"),
    (2023, "AlphaTauri", "Franz Tost", "Honda RBPT", "AT04", ["Yuki Tsunoda", "Nyck de Vries"], 8, 25,
     "AlphaTauri had a difficult final season under that name and changed drivers mid-year.",
     "a car with limited downforce that struggled in slow corners",
     "late-season upgrades in Singapore and Austin that made the car more competitive"),
    (2023, "Alfa Romeo", "Alessandro Alunni Bravi (team representative)", "Ferrari", "C43", ["Valtteri Bottas", "Zhou Guanyu"], 9, 16,
     "Alfa Romeo raced its final season under that name before the Sauber transition to Audi.",
     "a car with good straight-line speed but high tyre degradation",
     "a Monza and Singapore upgrade package"),
    (2023, "Haas", "Guenther Steiner", "Ferrari", "VF-23", ["Kevin Magnussen", "Nico Hülkenberg"], 10, 12,
     "Haas finished last after severe tyre degradation in races.",
     "a car that qualified well but suffered from very high tyre wear",
     "a United States Grand Prix upgrade with Red Bull-style sidepods"),
    # 2024
    (2024, "Red Bull Racing", "Christian Horner", "Honda RBPT", "RB20", ["Max Verstappen", "Sergio Pérez"], 3, 589,
     "Red Bull Racing won seven of the first ten races but lost the constructors' title as rivals caught up and Sergio Pérez struggled.",
     "an aggressive evolution with vertical sidepod inlets and a narrow cooling layout",
     "mid-season upgrades that made the car harder to drive and less balanced"),
    (2024, "Mercedes", "Toto Wolff", "Mercedes", "W15", ["Lewis Hamilton", "George Russell"], 4, 468,
     "Mercedes won four races in Lewis Hamilton's final season with the team.",
     "a new concept with the cockpit moved back and improved rear stability",
     "a front wing upgrade in Monaco that unlocked better balance"),
    (2024, "Ferrari", "Frédéric Vasseur", "Ferrari", "SF-24", ["Charles Leclerc", "Carlos Sainz"], 2, 652,
     "Ferrari won five races and finished just 14 points behind McLaren in the constructors' championship.",
     "a car focused on stable aerodynamics and better tyre management than the SF-23",
     "an Imola upgrade and a later floor update"),
    (2024, "McLaren", "Andrea Stella", "Mercedes", "MCL38", ["Lando Norris", "Oscar Piastri"], 1, 666,
     "McLaren won its first constructors' championship since 1998.",
     "a car with excellent high-speed corner performance and a very efficient floor",
     "a major Miami upgrade that made the car a front-runner"),
    (2024, "Aston Martin", "Mike Krack", "Mercedes", "AMR24", ["Fernando Alonso", "Lance Stroll"], 5, 94,
     "Aston Martin fell back to a lonely fifth place.",
     "an evolution of the AMR23 with a new sidepod design",
     "several updates that failed to deliver the expected gains"),
    (2024, "Alpine", "Bruno Famin, replaced by Oliver Oakes in August", "Renault", "A524", ["Esteban Ocon", "Pierre Gasly"], 6, 65,
     "Alpine started the season overweight and last but recovered to sixth with a double podium in Brazil.",
     "a radical redesign that was initially overweight",
     "weight reduction and a new floor through the season"),
    (2024, "Williams", "James Vowles", "Mercedes", "FW46", ["Alexander Albon", "Logan Sargeant"], 9, 17,
     "Williams had a difficult year with several costly crashes.",
     "a low-drag car that struggled with weight and balance",
     "weight-saving updates in the second half"),
    (2024, "RB", "Laurent Mekies", "Honda RBPT", "VCARB 01", ["Yuki Tsunoda", "Daniel Ricciardo"], 8, 46,
     "RB, the renamed AlphaTauri, scored regularly but finished eighth.",
     "a car sharing more parts with Red Bull Racing, such as the rear suspension",
     "a Barcelona floor upgrade"),
    (2024, "Kick Sauber", "Alessandro Alunni Bravi", "Ferrari", "C44", ["Valtteri Bottas", "Zhou Guanyu"], 10, 4,
     "Kick Sauber scored just four points ahead of the Audi takeover.",
     "a car with slow pit stops early on and poor tyre warm-up",
     "late-season upgrades that improved pace"),
    (2024, "Haas", "Ayao Komatsu", "Ferrari", "VF-24", ["Nico Hülkenberg", "Kevin Magnussen"], 7, 58,
     "Haas recovered to seventh in Ayao Komatsu's first year as team principal.",
     "a car focused on better tyre management than the VF-23",
     "a major Austin upgrade"),
    # 2025
    (2025, "Red Bull Racing", "Christian Horner, replaced by Laurent Mekies in July", "Honda RBPT", "RB21", ["Max Verstappen", "Yuki Tsunoda"], 3, 451,
     "Red Bull Racing struggled with car balance in the first half but Max Verstappen fought back to the title decider.",
     "a narrow operating window that was difficult for the second driver",
     "a floor upgrade at Monza that transformed late-season performance"),
    (2025, "Mercedes", "Toto Wolff", "Mercedes", "W16", ["George Russell", "Andrea Kimi Antonelli"], 2, 469,
     "Mercedes won races in Canada and Singapore and finished second.",
     "a car that was very strong in cool conditions but struggled with tyre overheating",
     "a new rear suspension that was later withdrawn"),
    (2025, "Ferrari", "Frédéric Vasseur", "Ferrari", "SF-25", ["Charles Leclerc", "Lewis Hamilton"], 4, 398,
     "Ferrari did not win a Grand Prix despite signing Lewis Hamilton.",
     "a new pull-rod front suspension concept",
     "a new floor in Austria and a new rear suspension in Belgium"),
    (2025, "McLaren", "Andrea Stella", "Mercedes", "MCL39", ["Lando Norris", "Oscar Piastri"], 1, 833,
     "McLaren won a second consecutive constructors' title, clinching it in Singapore, and Lando Norris won the drivers' title.",
     "an evolution of the MCL38 with exceptional tyre management and front-end grip",
     "a front suspension update and a mid-season floor"),
    (2025, "Aston Martin", "Andy Cowell", "Mercedes", "AMR25", ["Fernando Alonso", "Lance Stroll"], 7, 89,
     "Aston Martin focused on 2026, when Adrian Newey's first design and Honda engines arrive.",
     "an evolution with a new front wing concept",
     "a limited upgrade plan as resources moved to the 2026 car"),
    (2025, "Alpine", "Oliver Oakes, then Flavio Briatore from May", "Renault", "A525", ["Pierre Gasly", "Franco Colapinto"], 10, 22,
     "Alpine finished last in its final season with Renault engines before switching to Mercedes power in 2026.",
     "a car that was quick in qualifying but weak in races",
     "few upgrades as the team focused on 2026"),
    (2025, "Williams", "James Vowles", "Mercedes", "FW47", ["Alexander Albon", "Carlos Sainz"], 5, 137,
     "Williams had its best season in years, finishing fifth with a podium in Azerbaijan.",
     "a well-balanced, efficient car with strong straight-line speed",
     "development stopped early to focus on 2026"),
    (2025, "Racing Bulls", "Laurent Mekies, replaced by Alan Permane in July", "Honda RBPT", "VCARB 02", ["Isack Hadjar", "Liam Lawson"], 6, 92,
     "Racing Bulls scored regularly, highlighted by Isack Hadjar's podium at Zandvoort.",
     "a car with a good aerodynamic balance across circuit types",
     "a floor upgrade in mid-season"),
    (2025, "Kick Sauber", "Jonathan Wheatley", "Ferrari", "C45", ["Nico Hülkenberg", "Gabriel Bortoleto"], 9, 70,
     "Kick Sauber improved, with Nico Hülkenberg's first podium at Silverstone, before becoming Audi in 2026.",
     "a car that improved strongly after a mid-season upgrade",
     "a major Spanish Grand Prix upgrade"),
    (2025, "Haas", "Ayao Komatsu", "Ferrari", "VF-25", ["Esteban Ocon", "Oliver Bearman"], 8, 79,
     "Haas scored solid points with a new driver line-up.",
     "a car sensitive to ride height and setup",
     "a Zandvoort floor upgrade"),
]

REGULATIONS = {
    2023: ("Season 2023 was the second year of the ground-effect regulations introduced in 2022. "
           "To reduce porpoising (aerodynamic bouncing), the FIA raised the floor edges by 15 mm, raised the diffuser throat, "
           "and introduced stiffer floor deflection tests. The minimum car weight was 798 kg. "
           "The calendar had 22 races after the Emilia Romagna Grand Prix was cancelled because of flooding, "
           "and the Las Vegas Grand Prix returned as a night race. Six sprint events were held, with a new format "
           "in which a separate Sprint Shootout set the sprint grid. Pirelli supplied C1 to C5 slick compounds, "
           "and the DRS zones were shortened at some circuits because the DRS effect had become very powerful."),
    2024: ("Season 2024 was a year of regulation stability within the ground-effect era. The technical rules stayed very close to 2023, "
           "with a minimum car weight of 798 kg, so teams focused on refining their cars. "
           "The sprint format was changed: Sprint Qualifying took place on Friday and the sprint race and Grand Prix qualifying on Saturday, "
           "and parc fermé conditions were reset after the sprint. The calendar grew to a record 24 races. "
           "The rules for the 2026 cars, with new power units using around 50% electrical power and active aerodynamics, "
           "were published during the season. One point continued to be awarded for the fastest lap for drivers finishing in the top ten."),
    2025: ("Season 2025 was the final year of the ground-effect regulations introduced in 2022. "
           "The minimum car weight rose to 800 kg. The extra point for the fastest lap was removed. "
           "The FIA introduced stricter flexibility tests for front and rear wings to stop teams using 'mini-DRS' and flexing front wings, "
           "with the front-wing test tightened from the Spanish Grand Prix. A driver cooling kit became mandatory in extreme heat. "
           "The calendar had 24 races including six sprints. Teams split resources between 2025 and the completely new 2026 car, "
           "which uses smaller, lighter chassis, active aerodynamics and power units with much more electrical power."),
}
