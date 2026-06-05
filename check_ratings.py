import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

teams = ["Mexico", "South Africa"]
for team in teams:
    print(f"\n=== {team} ===")
    cur.execute("""
        SELECT player_name, rating, attack_utility, defense_utility, league_strength
        FROM player_profiles
        WHERE team_name = ? AND minutes > 0
        ORDER BY rating DESC
        LIMIT 5
    """, (team,))
    for row in cur.fetchall():
        print(f"{row[0]:30} rat:{row[1]:.2f} att:{row[2]:.1f} def:{row[3]:.1f} ls:{row[4]:.2f}")
conn.close()