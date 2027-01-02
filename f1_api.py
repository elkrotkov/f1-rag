"""Get facts from two free Formula 1 websites for the REST API agent: Jolpica-F1 and OpenF1.

The LLM only picks a kind of request and its values (season, race, driver). This file checks the
values and builds the URL, so the LLM never writes one.
"""

import http.client
import json
import re
import time
import unicodedata
import urllib.error
import urllib.request
from datetime import date

JOLPICA = "https://api.jolpi.ca/ergast/f1"  # results and standings since 1950
OPENF1 = "https://api.openf1.org/v1"  # details of each race since 2023
OPENF1_START = 2023

# What the agent can ask for. The LLM reads these descriptions to choose.
KINDS = {
    "race_results": "who finished where in one race, grid position, points (needs season and race)",
    "qualifying": "qualifying positions and times of one race (needs season and race)",
    "driver_standings": "drivers' championship of one season: places, points, wins (needs season)",
    "constructor_standings": "teams' championship of one season: places, points, wins (needs season)",
    "calendar": "all races of one season with dates (needs season)",
    "tyre_stints": f"tyres and stints in one race, {OPENF1_START} and later (needs season and race)",
    "pit_stops": f"pit stops in one race, {OPENF1_START} and later (needs season and race)",
    "race_control": "messages from race control in one race: penalties, flags, safety cars, "
                    f"{OPENF1_START} and later (needs season and race)",
}
RACE_KINDS = {"race_results", "qualifying", "tyre_stints", "pit_stops", "race_control"}
OPENF1_KINDS = {"tyre_stints", "pit_stops", "race_control"}

TIMEOUT = 15  # seconds to wait for a reply
PAUSE = 0.5  # seconds between two requests, to be polite
RETRY_WAIT = 2  # seconds before the only retry
MAX_FACTS = 10  # keep replies short

cache = {}  # url -> reply, so we never ask for the same URL twice in one run
last_request = 0.0


class ApiError(Exception):
    """No facts this time. The message says why."""


# --- Asking the websites ---
def get_json(url):
    """Download one URL and return its JSON data. Returns None if the website has no such data."""
    global last_request
    if url in cache:
        return cache[url]
    site = url.split("/")[2]
    request = urllib.request.Request(url, headers={"User-Agent": "f1-rag-learning-project/1.0"})
    for attempt in (1, 2):
        time.sleep(max(0.0, last_request + PAUSE - time.monotonic()))
        last_request = time.monotonic()
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
                cache[url] = json.load(response)
            return cache[url]
        except urllib.error.HTTPError as e:
            if e.code == 404:  # OpenF1 says 404 when it found nothing
                cache[url] = None
                return None
            busy = e.code == 429 or e.code >= 500  # 429 = too many requests, 500+ = server error
            if busy and attempt == 1:
                time.sleep(RETRY_WAIT)
                continue
            raise ApiError(f"{site} returned an error ({e.code}).") from e
        except ValueError as e:
            raise ApiError(f"{site} returned something we can't read.") from e
        except (OSError, http.client.HTTPException) as e:  # no connection, too slow or cut off
            raise ApiError(f"{site} could not be reached.") from e


def jolpica(path, table, rows):
    """One Jolpica reply: returns its list of rows and the URL."""
    url = f"{JOLPICA}/{path}/?limit=100"
    data = get_json(url)
    return (data["MRData"][table][rows] if data else []), url


def openf1(path):
    url = f"{OPENF1}/{path}"
    return get_json(url) or [], url


# --- Small helpers ---
def words(text):
    """The words in small letters without accents: "Sergio Pérez" -> ["sergio", "perez"]."""
    plain = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z0-9]+", plain)


def pick(wanted, items, name_of, what):
    """The one item whose name has all the wanted words. No match or several: stop, don't guess."""
    asked = set(words(wanted or "")) - {"grand", "prix", "gp"}
    found = [item for item in items if asked and asked <= set(words(name_of(item)))]
    if len(found) != 1:
        raise ApiError(f"{'Several matches' if found else 'No match'} for {what} {wanted!r}.")
    return found[0]


def make_fact(name, text, url):
    """One short fact with its own id, for example api-2024-monaco-grand-prix-results-charles-leclerc."""
    return {"id": "-".join(["api", *words(name)]), "text": text, "url": url}


def full_name(driver):
    return f"{driver['givenName']} {driver['familyName']}"


def only_driver(rows, driver):
    """Jolpica rows: only the asked driver, or the first ones if no driver was asked for."""
    if driver:
        return [pick(driver, rows, lambda row: full_name(row["Driver"]), "driver")]
    return rows[:MAX_FACTS]


def find_race(season, race):
    """Find the race in the season's calendar, by its name, city, country or circuit."""
    races, _ = jolpica(f"{season}/races", "RaceTable", "Races")
    try:
        return pick(race, races, lambda r: r["raceName"], "race")
    except ApiError:  # not in the official name, so look at the place too
        def place(r):
            where = r["Circuit"]["Location"]
            return f"{r['raceName']} {r['Circuit']['circuitName']} {where['locality']} {where['country']}"
        return pick(race, races, place, f"race in {season}:")


# --- One function per group of requests. Each returns a list of facts ---
def race_facts(kind, season, race, driver):
    """Jolpica: race results or qualifying."""
    title = f"{season} {race['raceName']}"
    path, rows_name = {"race_results": ("results", "Results"),
                       "qualifying": ("qualifying", "QualifyingResults")}[kind]
    races, url = jolpica(f"{season}/{race['round']}/{path}", "RaceTable", "Races")
    facts = []
    for row in only_driver(races[0][rows_name] if races else [], driver):
        who = f"{full_name(row['Driver'])} ({row['Constructor']['name']})"
        if kind == "qualifying":
            times = ", ".join(f"{q} {row[q]}" for q in ("Q1", "Q2", "Q3") if row.get(q))
            text = f"{title}, qualifying: {who} was number {row['position']}. Times: {times or 'none'}."
        else:
            # positionText is a number, or a letter if the driver was not classified.
            place = (f"finished number {row['position']}" if row["positionText"].isdigit()
                     else "was not classified")
            text = (f"{title}, race: {who} {place}, started number {row['grid']}, "
                    f"{row['points']} points, status: {row['status']}.")
        facts.append(make_fact(f"{title} {path} {full_name(row['Driver'])}", text, url))
    return facts


def standings_facts(kind, season, driver):
    """Jolpica: the championship of one season, for drivers or teams."""
    drivers = kind == "driver_standings"
    path, rows_name = (("driverstandings", "DriverStandings") if drivers
                       else ("constructorstandings", "ConstructorStandings"))
    lists, url = jolpica(f"{season}/{path}", "StandingsTable", "StandingsLists")
    rows = lists[0][rows_name] if lists else []
    when = "final" if season < date.today().year else f"after round {lists[0]['round']}" if lists else ""
    facts = []
    for row in only_driver(rows, driver) if drivers else rows[:MAX_FACTS]:
        name = full_name(row["Driver"]) if drivers else row["Constructor"]["name"]
        place = row.get("position", row["positionText"])
        text = (f"{season} {'drivers' if drivers else 'teams'}' championship ({when}): {name} is number "
                f"{place} with {row['points']} points, {row['wins']} wins.")
        facts.append(make_fact(f"{season} {path} {name}", text, url))
    return facts


def calendar_facts(season):
    races, url = jolpica(f"{season}/races", "RaceTable", "Races")
    if not races:
        return []
    text = "; ".join(f"{r['round']}. {r['raceName']}, {r['date']}" for r in races)
    return [make_fact(f"{season} calendar", f"{season} season, {len(races)} races: {text}.", url)]


def openf1_facts(kind, season, race, driver):
    """OpenF1 needs several steps: find the race session, then its drivers, then the details."""
    sessions, _ = openf1(f"sessions?year={season}&session_name=Race")
    found = [s for s in sessions if s["date_start"][:10] == race["date"]]
    if len(found) != 1:
        raise ApiError(f"OpenF1 has no session for the {season} {race['raceName']}.")
    key = int(found[0]["session_key"])
    drivers, _ = openf1(f"drivers?session_key={key}")
    if driver:
        drivers = [pick(driver, drivers, lambda d: d["full_name"], "driver")]
    title = f"{season} {race['raceName']}"

    if kind == "race_control":
        rows, url = openf1(f"race_control?session_key={key}")
        if driver:  # some messages name the car only in the text
            number = drivers[0]["driver_number"]
            rows = [r for r in rows if r["driver_number"] == number
                    or re.search(rf"\bCARS? {number}\b|\({drivers[0]['name_acronym']}\)", r["message"])]
        else:
            rows = [r for r in rows if re.search("PENALTY|SAFETY CAR|RED FLAG", r["message"])]
        return [
            make_fact(f"{title} race control {driver or ''} {n:02}",
                      f"{title}, race control, lap {r['lap_number']}: {r['message'][:200]}", url)
            for n, r in enumerate(rows[:MAX_FACTS], start=1)
        ]

    rows, url = openf1(f"{'stints' if kind == 'tyre_stints' else 'pit'}?session_key={key}")
    facts = []
    for d in drivers:
        own = [r for r in rows if r["driver_number"] == d["driver_number"]]
        if kind == "tyre_stints":
            parts = [f"{r['compound']} laps {r['lap_start']}-{r['lap_end']}" for r in own]
        else:
            parts = [f"lap {r['lap_number']}, {r['lane_duration']} s in the pit lane" for r in own]
        if parts:
            name = d["full_name"].title()
            facts.append(make_fact(f"{title} {kind} {name}",
                                   f"{title}, {kind.replace('_', ' ')} of {name}: {'; '.join(parts)}.", url))
    return facts[:MAX_FACTS]


def get_facts(kind, season, race=None, driver=None):
    """Check the values the LLM chose, ask the right website, and return a list of short facts."""
    if kind not in KINDS:
        raise ApiError(f"Unknown kind of request: {kind!r}.")
    if type(season) is not int or not 1950 <= season <= date.today().year:
        raise ApiError(f"{kind}: no valid season ({season}).")
    if kind in OPENF1_KINDS and season < OPENF1_START:
        raise ApiError(f"{kind}: OpenF1 has data only from {OPENF1_START}, not for {season}.")
    try:
        if kind in RACE_KINDS:
            found = find_race(season, race)
            facts = (openf1_facts if kind in OPENF1_KINDS else race_facts)(kind, season, found, driver)
        elif kind == "calendar":
            facts = calendar_facts(season)
        else:
            facts = standings_facts(kind, season, driver)
    except (KeyError, IndexError, TypeError, AttributeError) as e:
        raise ApiError(f"{kind} {season}: the reply looks different than expected.") from e
    if not facts:
        raise ApiError(f"{kind} {season} {race or ''}: the website has no data.")
    return facts
