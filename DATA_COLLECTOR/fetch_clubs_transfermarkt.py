"""Fetch real club affiliation (and market value) for every player from
Transfermarkt national-team squad pages and store them in players.db.

Transfermarkt does not block national-team squad pages, so we fetch one page
per national team (~46 requests total) instead of one request per player.

The scraped data is cached to ``transfermarkt_squads.json`` so that the
rating recomputation step is reproducible without re-scraping.
"""
import json
import os
import re
import sqlite3
import time
import unicodedata
import urllib.parse

import requests
from bs4 import BeautifulSoup

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(PROJECT_ROOT, "DATA", "players.db")
CACHE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "transfermarkt_squads.json")

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}

# Search query to use for each DB team name (override where the DB name does
# not match Transfermarkt's English label well enough for the search).
SEARCH_QUERY = {
    "Iran": "Iran",
    "South Korea": "South Korea",
    "Ivory Coast": "Cote d'Ivoire",
    "DR Congo": "DR Congo",
    "Curacao": "Curacao",
    "USA": "United States",
    "Bosnia and Herzegovina": "Bosnia",
}

# Tokens that mark a search result as a youth / women / B team -> skip.
EXCLUDE_TOKENS = ("u15", "u16", "u17", "u18", "u19", "u20", "u21", "u23",
                  "women", "frauen", "femenina", "olympic", " ii", " b")


def strip_accents(text):
    return "".join(
        c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c)
    )


def norm_name(name):
    """Normalize a player name for matching (lowercase, no accents/punct)."""
    name = strip_accents(name or "").lower()
    name = re.sub(r"[^a-z\s]", " ", name)
    return re.sub(r"\s+", " ", name).strip()


def parse_market_value(text):
    """'€12.00m' -> 12000000.0, '€800k' -> 800000.0."""
    if not text:
        return 0.0
    text = text.replace("\xa0", " ").strip().lower().replace("€", "")
    mult = 1.0
    if text.endswith("m"):
        mult, text = 1_000_000.0, text[:-1]
    elif text.endswith("k"):
        mult, text = 1_000.0, text[:-1]
    try:
        return float(text.strip()) * mult
    except ValueError:
        return 0.0


def find_team_id(query):
    """Search Transfermarkt and return the national-team verein id."""
    url = "https://www.transfermarkt.com/schnellsuche/ergebnis/schnellsuche?query=" + urllib.parse.quote(query)
    resp = requests.get(url, headers=HEADERS, timeout=25)
    soup = BeautifulSoup(resp.content, "html.parser")
    norm_q = norm_name(query)
    fallback = None
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if "/startseite/verein/" not in href:
            continue
        label = a.get_text(strip=True)
        if not label:
            continue
        low = label.lower()
        if any(tok in low for tok in EXCLUDE_TOKENS):
            continue
        match = re.search(r"/startseite/verein/(\d+)", href)
        if not match:
            continue
        tid = int(match.group(1))
        if norm_name(label) == norm_q:
            return tid
        if fallback is None:
            fallback = tid
    return fallback


def fetch_squad(team_id):
    """Return list of dicts {name, club, market_value_eur} for a team page."""
    url = f"https://www.transfermarkt.com/verein/startseite/verein/{team_id}"
    resp = requests.get(url, headers=HEADERS, timeout=25)
    soup = BeautifulSoup(resp.content, "html.parser")
    table = soup.find("table", class_="items")
    if not table:
        return []
    players = []
    for row in table.find_all("tr", class_=["odd", "even"]):
        cells = row.find_all("td")
        if len(cells) < 4:
            continue
        name = cells[3].get_text(strip=True)
        if not name:
            continue
        club = ""
        for a in row.find_all("a", href=True):
            if "/verein/" in a["href"] and a.get("title"):
                club = a["title"].strip()
                break
        mv = parse_market_value(cells[-1].get_text(strip=True))
        players.append({"name": name, "club": club, "market_value_eur": mv})
    return players


def scrape_all(teams):
    """Discover ids + scrape squads for every team, with on-disk caching."""
    cache = {}
    if os.path.exists(CACHE_PATH):
        with open(CACHE_PATH, encoding="utf-8") as f:
            cache = json.load(f)
    for team in teams:
        if team in cache and cache[team].get("players"):
            print(f"[cache] {team}: {len(cache[team]['players'])} players")
            continue
        query = SEARCH_QUERY.get(team, team)
        try:
            tid = find_team_id(query)
            time.sleep(1.5)
            players = fetch_squad(tid) if tid else []
        except Exception as exc:  # network hiccup -> keep going
            print(f"[error] {team}: {exc}")
            tid, players = None, []
        cache[team] = {"team_id": tid, "players": players}
        print(f"[scrape] {team}: id={tid} players={len(players)}")
        with open(CACHE_PATH, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False, indent=2)
        time.sleep(2)
    return cache


def update_db(cache):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cols = {r[1] for r in cur.execute("PRAGMA table_info(player_profiles)")}
    if "market_value_eur" not in cols:
        cur.execute("ALTER TABLE player_profiles ADD COLUMN market_value_eur REAL DEFAULT 0")
    conn.commit()

    matched = total = 0
    for team, data in cache.items():
        squad = data.get("players") or []
        by_name = {norm_name(p["name"]): p for p in squad}
        rows = cur.execute(
            "SELECT player_name FROM player_profiles WHERE team_name=?", (team,)
        ).fetchall()
        for (pname,) in rows:
            total += 1
            tm = by_name.get(norm_name(pname))
            if tm is None:
                # token-overlap fallback (handles word-order / partial names)
                want = set(norm_name(pname).split())
                best, best_score = None, 0
                for key, p in by_name.items():
                    score = len(want & set(key.split()))
                    if score > best_score:
                        best, best_score = p, score
                if best_score >= 1:
                    tm = best
            if tm and tm.get("club"):
                cur.execute(
                    "UPDATE player_profiles SET club=?, market_value_eur=? "
                    "WHERE team_name=? AND player_name=?",
                    (tm["club"], tm.get("market_value_eur", 0.0), team, pname),
                )
                matched += 1
        conn.commit()
    conn.close()
    print(f"Clubs matched for {matched}/{total} players")
    return matched, total


if __name__ == "__main__":
    conn = sqlite3.connect(DB_PATH)
    teams = [r[0] for r in conn.execute(
        "SELECT DISTINCT team_name FROM player_profiles ORDER BY team_name")]
    conn.close()
    cache = scrape_all(teams)
    update_db(cache)
