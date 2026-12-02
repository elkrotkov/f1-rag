"""Build data/f1_docs.jsonl from the structured fact files in this folder.

Run:  python scripts/build_dataset.py

Facts live in facts_*.py; this script only renders them into self-contained text documents
with metadata. Because every document is rendered from the same facts, results, strategies
and standings can never contradict each other.
"""
import hashlib
import json
import re
import unicodedata
from pathlib import Path

from facts_circuits import CIRCUITS, CORNERS
from facts_drivers import DRIVERS, SEASON_ENTRIES
from facts_races import RACES
from facts_teams import MIN_WEIGHT, REGULATIONS, TEAM_SEASONS, TEAMS

OUT = Path(__file__).resolve().parent.parent / "data" / "f1_docs.jsonl"


def slug(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def ordinal(n: int) -> str:
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def doc(id_, text, *, doc_type, season=None, seasons=None, round_=None, grand_prix=None,
        circuit=None, country=None, drivers=(), teams=()):
    return {
        "id": id_,
        "text": " ".join(text.split()),
        "metadata": {
            "doc_type": doc_type,
            "season": season,
            "seasons": seasons if seasons is not None else ([season] if season else []),
            "round": round_,
            "grand_prix": grand_prix,
            "circuit": circuit,
            "country": country,
            "drivers": list(dict.fromkeys(drivers)),
            "teams": list(dict.fromkeys(teams)),
            "source": "synthetic",
        },
    }


# --------------------------------------------------------------------------- season-level docs
def driver_profiles():
    for season, name, team, mate, pos, pts, note in SEASON_ENTRIES:
        d = DRIVERS[name]
        text = (
            f"{name} driver profile for the {season} Formula 1 season. {name} is a {d['nationality']} racing driver, "
            f"born in {d['born']}. He made his Formula 1 debut in {d['debut']}. {d['career']} "
            f"In the {season} season {name} drove for {team} alongside {mate}. {note} "
            f"{name} finished the {season} Drivers' Championship in {ordinal(pos)} place with {pts} points. "
            f"The {season} season came {season - int(d['debut'][:4])} years after {name}'s Formula 1 debut. "
            f"Driving style: {name} is known for {d['style']}"
        )
        yield doc(f"{season}-driver-profile-{slug(name)}", text, doc_type="driver_profile", season=season,
                  country=d["country"], drivers=[name], teams=[team])


def team_profiles():
    for season, team, tp, engine, chassis, drivers, pos, pts, summary, _concept, _upg in TEAM_SEASONS:
        t = TEAMS[team]
        text = (
            f"{team} team profile for the {season} Formula 1 season. {team} is based in {t['base']}. "
            f"In {season} the team principal was {tp}, and the team used {engine} power units in its {chassis} car. "
            f"Its race drivers were {drivers[0]} and {drivers[1]}. {summary} "
            f"{team} finished the {season} Constructors' Championship in {ordinal(pos)} place with {pts} points. "
            f"Key facts for {team} in {season}: team principal {tp}; engine supplier {engine}; car {chassis}. "
            f"In {season}, {team} competed against nine other teams on a calendar of "
            f"{'22' if season == 2023 else '24'} Grands Prix, all running cars built to the ground-effect technical regulations introduced in 2022."
        )
        yield doc(f"{season}-team-profile-{slug(team)}", text, doc_type="team_profile", season=season,
                  country=t["country"], drivers=drivers, teams=[team])


def car_specs():
    for season, team, _tp, engine, chassis, drivers, _pos, _pts, _summary, concept, upgrades in TEAM_SEASONS:
        text = (
            f"The {team} {chassis} was the team's car for the {season} Formula 1 season, driven by {drivers[0]} and {drivers[1]}. "
            f"Chassis: {chassis}, a carbon-fibre composite monocoque built to the ground-effect regulations. "
            f"Power unit: {engine}, a 1.6-litre turbocharged V6 hybrid with an MGU-K energy recovery system, producing around 1,000 hp in total. "
            f"Aerodynamic concept: {concept}. "
            f"Key upgrades during {season}: {upgrades}. "
            f"Minimum weight including the driver: {MIN_WEIGHT[season]} kg. "
            f"The {chassis} raced in every Grand Prix of the {season} season for {team}. "
            f"Like all {season} cars, the {chassis} used 18-inch Pirelli tyres, an eight-speed sequential gearbox and a DRS rear wing for overtaking."
        )
        yield doc(f"{season}-car-spec-{slug(team)}", text, doc_type="car_spec", season=season,
                  country=TEAMS[team]["country"], drivers=drivers, teams=[team])


def regulations():
    for season, text in REGULATIONS.items():
        yield doc(f"{season}-regulations", f"Formula 1 regulations for {season}. {text}",
                  doc_type="regulations", season=season)


# --------------------------------------------------------------------------- circuit docs
def seasons_text(seasons):
    return f"{seasons[0]} to {seasons[-1]}" if len(seasons) > 1 else str(seasons[0])


def circuits():
    for gp, c in CIRCUITS.items():
        text = (
            f"{c['circuit']}, home of the {gp} Grand Prix ({c['country']}). "
            f"Lap length: {c['length_km']} km. Race distance: {c['laps']} laps. Corners: {c['corners']}. DRS zones: {c['drs_zones']}. "
            f"{c['description']} Layout history: {c['layout_changes']} "
            f"This description applies to the layout used from {seasons_text(c['seasons'])}."
        )
        yield doc(f"circuit-{slug(gp)}", text, doc_type="circuit", seasons=c["seasons"],
                  grand_prix=gp, circuit=c["circuit"], country=c["country"])


def corners():
    for gp, rows in CORNERS.items():
        c = CIRCUITS[gp]
        for num, name, direction, kmh, gear, braking, note in rows:
            label = f"Turn {num}" + (f" ({name})" if name else "")
            speed = "slow" if kmh <= 110 else "medium-speed" if kmh < 180 else "fast"
            text = (
                f"{label} at the {c['circuit']}, {gp} Grand Prix. It is a {speed} {direction}-hand corner "
                f"with an apex speed of about {kmh} km/h, taken in gear {gear}. {braking} {note} "
                f"It is corner {num} of {len(rows)} on the {gp} lap. "
                f"This corner description applies to the {gp} layout used from {seasons_text(c['seasons'])}."
            )
            yield doc(f"{slug(gp)}-turn-{num:02d}", text, doc_type="circuit_corner", seasons=c["seasons"],
                      grand_prix=gp, circuit=c["circuit"], country=c["country"])


# --------------------------------------------------------------------------- race docs
def stop_duration(driver: str, lap: int) -> float:
    h = int(hashlib.md5(f"{driver}-{lap}".encode()).hexdigest(), 16)
    return round(2.0 + (h % 150) / 100, 1)


def race_docs():
    for r in RACES:
        gp, season = r["grand_prix"], r["season"]
        c = CIRCUITS[gp]
        title = f"{season} {gp} Grand Prix"
        base = dict(season=season, round_=r["round"], grand_prix=gp, circuit=c["circuit"], country=c["country"])
        team_of = r["team_of"]
        all_teams = list(dict.fromkeys(team_of.values()))
        prefix = f"{season}-{slug(gp)}"

        def mentioned(text):
            drivers = [n for n in team_of if n in text]
            teams = [t for t in all_teams if t in text] + [team_of[n] for n in drivers]
            return drivers, teams

        def race_doc(kind, text, drivers=None, teams=None):
            md, mt = mentioned(text)
            return doc(f"{prefix}-{kind.replace('_', '-')}", text, doc_type=kind,
                       drivers=drivers if drivers is not None else md,
                       teams=teams if teams is not None else mt, **base)

        intro = f"{title}, round {r['round']} of the {season} season, held on {r['date']} at the {c['circuit']} over {r['laps']} laps."
        yield race_doc("race_report", f"Race report: {intro} {r['report_text']}")
        yield race_doc("performance_analysis", f"Performance analysis of the {title}: where drivers gained and lost time. {r['performance_text']}")
        yield race_doc("weather", f"Weather at the {title} ({r['date']}). {r['weather_text']}")
        yield race_doc("incidents", f"Incidents, penalties, safety cars and red flags at the {title}. {r['incidents_text']}")

        grid = "; ".join(f"{i}. {n} ({team_of[n]})" for i, n in enumerate(r["grid"], 1))
        yield race_doc("qualifying",
                       f"Qualifying for the {title}. Pole position time: {r['pole_time']}. {r['qualifying_text']} Starting grid: {grid}.",
                       drivers=r["grid"], teams=all_teams)

        # pit stops, derived from strategies
        stops, red_flag_changes = [], []
        for n, stints in r["strategies"].items():
            for prev, nxt in zip(stints, stints[1:]):
                lap = prev[2]
                if r["red_flag_lap"] and lap == r["red_flag_lap"]:
                    red_flag_changes.append(f"{n} ({prev[0]} to {nxt[0]})")
                else:
                    stops.append((lap, n, prev[0], nxt[0]))
        stops.sort()
        lines = [f"{n} ({team_of[n]}) lap {lap}, {a} to {b}, {stop_duration(n, lap)} s stationary"
                 for lap, n, a, b in stops]
        text = f"Pit stops at the {title}. "
        if red_flag_changes:
            text += (f"The race was red-flagged on lap {r['red_flag_lap']}, and these drivers changed tyres in the pit lane during the stoppage, "
                     f"which did not count as timed pit stops: {', '.join(red_flag_changes)}. ")
        text += f"Timed pit stops during the race ({len(stops)} in total): " + ("; ".join(lines) if lines else "none") + "."
        sd, st = mentioned(text)
        yield doc(f"{prefix}-pit-stops", text, doc_type="pit_stops", drivers=sd, teams=st, **base)

        dstand = sorted(r["standings_drivers"], key=lambda x: -x[1])
        tstand = sorted(r["standings_teams"], key=lambda x: -x[1])
        text = (
            f"Championship standings after the {title} (round {r['round']} of {season}). "
            f"Constructors' Championship (team standings) after round {r['round']}: "
            + "; ".join(f"{i}. {t} {p} points" for i, (t, p) in enumerate(tstand, 1))
            + f". {tstand[0][0]} was leading the Constructors' Championship after the {title}, "
              f"{tstand[0][1] - tstand[1][1]} points ahead of {tstand[1][0]}. "
            + f"Drivers' Championship top ten after round {r['round']}: "
            + "; ".join(f"{i}. {n} ({team_of[n]}) {p} points" for i, (n, p) in enumerate(dstand, 1))
            + f". {dstand[0][0]} was leading the Drivers' Championship."
        )
        yield doc(f"{prefix}-standings", text, doc_type="standings",
                  drivers=[n for n, _ in dstand], teams=[t for t, _ in tstand], **base)

        # tyre strategy, one per driver
        dnf = r.get("dnf", [])
        for n, stints in r["strategies"].items():
            grid_pos = r["grid"].index(n) + 1
            if n in dnf:
                outcome = f"retired on lap {stints[-1][2]}"
            else:
                outcome = f"finished {ordinal(r['result'].index(n) + 1)}"
            stint_txt = "; ".join(f"{cmp} tyres from lap {a} to lap {b} ({b - a + 1} laps)" for cmp, a, b in stints)
            used = list(dict.fromkeys(cmp for cmp, _, _ in stints))
            text = (
                f"Tyre strategy of {n} ({team_of[n]}) at the {title}. {r['compounds']}. "
                f"{n} started from {ordinal(grid_pos)} on the {stints[0][0]} compound and {outcome}. "
                f"Tyre compounds used by {n}: {', '.join(used)}. Stints: {stint_txt}. "
                f"{r['strategy_notes'].get(n, '')}"
            )
            yield doc(f"{prefix}-tyre-strategy-{slug(n)}", text, doc_type="tyre_strategy",
                      drivers=[n], teams=[team_of[n]], **base)


def main():
    builders = [driver_profiles, team_profiles, car_specs, regulations, circuits, corners, race_docs]
    OUT.parent.mkdir(exist_ok=True)
    count = 0
    with OUT.open("w", encoding="utf-8") as f:
        for build in builders:
            for d in build():
                f.write(json.dumps(d, ensure_ascii=False) + "\n")
                count += 1
    print(f"Wrote {count} documents to {OUT}")


if __name__ == "__main__":
    main()
