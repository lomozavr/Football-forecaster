"""Recompute player ratings on an ABSOLUTE, comparable scale.

Root cause of "Curacao beats Germany": the previous rating was
``6.5 + goals*0.3 + assists*0.2 + ...`` computed only from a player's stats in
his own national-team matches. Players of weak nations padded stats against
weak opposition and out-rated elite players. There was no anchor to real-world
quality (club, league, market value, national-team strength).

The new rating blends:
  * market value (log-scaled)        -> individual real-world quality
  * national-team Elo (team_factor)  -> absolute team anchor
  * league strength of the club      -> level of competition
  * per-90 goal involvement          -> small recent-production bonus

attack/defense utilities are derived from the rating with the club's league
strength and a position tilt baked in, so the prediction layer can simply
average them.
"""
import math
import os
import sqlite3

try:
    from .team_base import team_factor
    from .league_strength import league_strength_for_club
except ImportError:  # allow running as a plain script
    import sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from MODEL.team_base import team_factor
    from MODEL.league_strength import league_strength_for_club

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "DATA", "players.db")

POS_ATTACK = {"FW": 1.10, "MF": 1.00, "DF": 0.85, "GK": 0.70}
POS_DEFENSE = {"FW": 0.80, "MF": 0.95, "DF": 1.12, "GK": 1.20}


def _mv_score(market_value_eur):
    """Log-scale market value to roughly [0, 1] (≈€100M -> 1)."""
    mv_m = max(0.0, (market_value_eur or 0.0) / 1_000_000.0)
    return max(0.0, min(1.0, math.log10(mv_m + 1.0) / math.log10(101.0)))


def compute_rating(team_name, market_value_eur, club, goals, assists, minutes):
    team_f = team_factor(team_name)
    if market_value_eur and market_value_eur > 0:
        base_q = _mv_score(market_value_eur)
    else:
        base_q = team_f  # unknown market value -> lean on national-team level
    quality = 0.6 * base_q + 0.4 * team_f  # 0..1

    rating = 4.0 + quality * 5.5

    # small per-90 production bonus (needs a meaningful sample)
    if minutes and minutes >= 180:
        gi90 = (goals + 0.5 * assists) / (minutes / 90.0)
        rating += min(gi90, 1.5) * 0.3

    return max(3.5, min(9.7, rating))


def utilities(rating, position, club):
    ls = league_strength_for_club(club)
    pos = (position or "MF").upper()
    atk = rating * 10.0 * ls * POS_ATTACK.get(pos, 1.0)
    dfn = rating * 10.0 * ls * POS_DEFENSE.get(pos, 1.0)
    return atk, dfn, (atk + dfn) / 2.0, ls


def recompute(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cols = {r[1] for r in cur.execute("PRAGMA table_info(player_profiles)")}
    if "form_factor" not in cols:
        cur.execute("ALTER TABLE player_profiles ADD COLUMN form_factor REAL DEFAULT 1.0")
    if "market_value_eur" not in cols:
        cur.execute("ALTER TABLE player_profiles ADD COLUMN market_value_eur REAL DEFAULT 0")
    conn.commit()

    rows = cur.execute(
        "SELECT id, team_name, position, club, market_value_eur, goals, assists, minutes "
        "FROM player_profiles"
    ).fetchall()

    for pid, team, position, club, mv, goals, assists, minutes in rows:
        rating = compute_rating(team, mv, club, goals or 0, assists or 0, minutes or 0)
        atk, dfn, match, ls = utilities(rating, position, club)
        cur.execute(
            "UPDATE player_profiles SET rating=?, attack_utility=?, defense_utility=?, "
            "match_utility=?, league_strength=? WHERE id=?",
            (round(rating, 2), round(atk, 2), round(dfn, 2), round(match, 2), round(ls, 3), pid),
        )
    conn.commit()
    refresh_team_profiles(cur)
    conn.commit()
    conn.close()
    print(f"Recomputed ratings for {len(rows)} players.")


def refresh_team_profiles(cur):
    """Rebuild the team_profiles table (used by the legacy WEB/app_simple.py)
    from the recomputed top-15 player utilities so both apps stay consistent."""
    from datetime import datetime, timezone
    now = datetime.now(timezone.utc).isoformat()
    teams = [r[0] for r in cur.execute("SELECT DISTINCT team_name FROM player_profiles")]
    for team in teams:
        rows = cur.execute(
            "SELECT attack_utility, defense_utility, match_utility FROM player_profiles "
            "WHERE team_name=? ORDER BY rating DESC LIMIT 15", (team,)
        ).fetchall()
        if not rows:
            continue
        n = len(rows)
        atk = sum(r[0] for r in rows) / n
        dfn = sum(r[1] for r in rows) / n
        frm = sum(r[2] for r in rows) / n
        cur.execute(
            "INSERT INTO team_profiles (team_name, attack_strength, "
            "defense_strength, form_strength, updated_at) VALUES (?,?,?,?,?) "
            "ON CONFLICT(team_name) DO UPDATE SET attack_strength=excluded.attack_strength, "
            "defense_strength=excluded.defense_strength, form_strength=excluded.form_strength, "
            "updated_at=excluded.updated_at",
            (team, round(atk, 2), round(dfn, 2), round(frm, 2), now),
        )


if __name__ == "__main__":
    recompute()
