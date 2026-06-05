import sqlite3
import os

from .team_base import team_factor


def get_db_path():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    return os.path.join(project_root, 'DATA', 'players.db')


def get_team_strength(team_name, config=None):
    """Absolute team strength on a 0-100 scale.

    Reads the recomputed per-player utilities (which already encode market
    value, league strength and the national-team anchor) from
    ``player_profiles`` and blends the squad average with the team's Elo
    factor so weak nations cannot out-rate strong ones.
    """
    conn = sqlite3.connect(get_db_path())
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT match_utility * COALESCE(form_factor, 1.0)
        FROM player_profiles
        WHERE team_name = ?
        ORDER BY rating DESC
        LIMIT 15
        """,
        (team_name,),
    )
    rows = [r[0] for r in cursor.fetchall()]
    conn.close()

    anchor = team_factor(team_name) * 100.0  # 0..100 absolute baseline
    if not rows:
        return anchor

    squad = sum(rows) / len(rows)
    strength = 0.6 * squad + 0.4 * anchor
    return min(100.0, max(0.0, strength))
