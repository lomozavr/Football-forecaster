import sqlite3, os
DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.execute("SELECT DISTINCT club FROM player_profiles WHERE team_name='Curacao' AND club != ''")
for row in cur.fetchall():
    print(row[0])
conn.close()