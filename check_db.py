import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Количество команд и игроков
cursor.execute("SELECT COUNT(DISTINCT team_name) FROM player_profiles")
teams = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(*) FROM player_profiles")
players = cursor.fetchone()[0]

print(f"📊 Статистика базы данных:")
print(f"   🏆 Команд: {teams}")
print(f"   👥 Игроков: {players}")

# Топ-10 команд
print(f"\n🏆 Топ-10 команд по силе:")
cursor.execute("""
    SELECT team_name, ROUND((attack_strength + defense_strength + form_strength)/3, 1) as power
    FROM team_profiles 
    ORDER BY power DESC 
    LIMIT 10
""")
for row in cursor.fetchall():
    team, power = row[0], row[1]
    print(f"   {team:<25} {power}")

# Все команды
print(f"\n📋 Все команды в базе:")
cursor.execute("SELECT DISTINCT team_name FROM player_profiles ORDER BY team_name")
for row in cursor.fetchall():
    team = row[0]
    cursor.execute("SELECT COUNT(*) FROM player_profiles WHERE team_name = ?", (team,))
    count = cursor.fetchone()[0]
    print(f"   {team:<30} {count} игроков")

conn.close()