"""Player recent-form system (last 5 matches -> form_factor).

Automated scraping of the last-5-matches feed is blocked by FBref and
Sofascore, so this module is built around an explicit ``player_matches`` store
that can be populated manually, from a CSV, or from any future data source.
Given those rows it computes an opponent-adjusted, time-decayed form factor and
writes it back to ``player_profiles.form_factor`` where the prediction layer
picks it up.

Pipeline:
    1. ``ingest_matches(records)``        -- upsert recent matches
    2. ``recompute_form_factors()``       -- last 5 -> form_factor per player
    3. prediction multiplies attack/defense utilities by form_factor
"""
import os
import sqlite3

try:
    from .player_form import calculate_weighted_form
    from .team_base import team_factor
except ImportError:
    import sys
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from MODEL.player_form import calculate_weighted_form
    from MODEL.team_base import team_factor

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "DATA", "players.db")

NEUTRAL_RATING = 7.0   # an average performance
FORM_MIN, FORM_MAX = 0.85, 1.15
RECENT_N = 5


def ensure_schema(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS player_matches (
            team_name TEXT NOT NULL,
            player_name TEXT NOT NULL,
            match_date TEXT NOT NULL,
            opponent TEXT,
            opponent_strength REAL DEFAULT 0.5,
            minutes INTEGER DEFAULT 0,
            rating REAL DEFAULT 0,
            goals INTEGER DEFAULT 0,
            assists INTEGER DEFAULT 0,
            PRIMARY KEY (team_name, player_name, match_date)
        )
    """)
    cols = {r[1] for r in conn.execute("PRAGMA table_info(player_profiles)")}
    if "form_factor" not in cols:
        conn.execute("ALTER TABLE player_profiles ADD COLUMN form_factor REAL DEFAULT 1.0")
    conn.commit()


def ingest_matches(records, db_path=DB_PATH):
    """Upsert recent-match rows.

    Each record is a dict with keys: team_name, player_name, match_date,
    and optionally opponent, opponent_strength, minutes, rating, goals, assists.
    If ``opponent`` is a known national team and ``opponent_strength`` is not
    provided, it is derived from that team's Elo factor.
    """
    conn = sqlite3.connect(db_path)
    ensure_schema(conn)
    for r in records:
        opp = r.get("opponent")
        opp_strength = r.get("opponent_strength")
        if opp_strength is None:
            opp_strength = team_factor(opp) if opp else 0.5
        conn.execute("""
            INSERT INTO player_matches
                (team_name, player_name, match_date, opponent, opponent_strength,
                 minutes, rating, goals, assists)
            VALUES (?,?,?,?,?,?,?,?,?)
            ON CONFLICT(team_name, player_name, match_date) DO UPDATE SET
                opponent=excluded.opponent,
                opponent_strength=excluded.opponent_strength,
                minutes=excluded.minutes, rating=excluded.rating,
                goals=excluded.goals, assists=excluded.assists
        """, (
            r["team_name"], r["player_name"], r["match_date"], opp, opp_strength,
            r.get("minutes", 0), r.get("rating", 0.0),
            r.get("goals", 0), r.get("assists", 0),
        ))
    conn.commit()
    conn.close()


def _opponent_adjust(rating, opponent_strength):
    """A 7.0 against a strong side is worth more than against a weak one."""
    return rating * (0.6 + 0.8 * max(0.0, min(1.0, opponent_strength)))


def compute_form_factor(matches):
    """matches: list of dicts (newest first) with rating + opponent_strength."""
    if not matches:
        return 1.0
    adj = [_opponent_adjust(m["rating"], m.get("opponent_strength", 0.5)) for m in matches[:RECENT_N]]
    weighted = calculate_weighted_form(adj)
    neutral = _opponent_adjust(NEUTRAL_RATING, 0.5)
    factor = weighted / neutral
    return max(FORM_MIN, min(FORM_MAX, factor))


def recompute_form_factors(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    ensure_schema(conn)
    conn.row_factory = sqlite3.Row
    pairs = conn.execute(
        "SELECT DISTINCT team_name, player_name FROM player_matches").fetchall()
    updated = 0
    for row in pairs:
        matches = conn.execute("""
            SELECT rating, opponent_strength FROM player_matches
            WHERE team_name=? AND player_name=?
            ORDER BY match_date DESC LIMIT ?
        """, (row["team_name"], row["player_name"], RECENT_N)).fetchall()
        factor = compute_form_factor([dict(m) for m in matches])
        conn.execute(
            "UPDATE player_profiles SET form_factor=? WHERE team_name=? AND player_name=?",
            (round(factor, 3), row["team_name"], row["player_name"]),
        )
        updated += 1
    conn.commit()
    conn.close()
    print(f"Updated form_factor for {updated} players from recent matches.")
    return updated


if __name__ == "__main__":
    # No automated feed available (FBref/Sofascore block scraping); this just
    # ensures the schema exists and recomputes from whatever has been ingested.
    conn = sqlite3.connect(DB_PATH)
    ensure_schema(conn)
    conn.close()
    recompute_form_factors()
