import sqlite3
import os
from datetime import datetime, timezone

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')

# 1. Удаляем дубликаты (если ещё остались)
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.execute("""
    DELETE FROM player_profiles
    WHERE id NOT IN (
        SELECT MIN(id)
        FROM player_profiles
        GROUP BY team_name, player_name
    )
""")
conn.commit()

# 2. Создаём уникальный индекс (если ещё нет)
try:
    cur.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_team_player ON player_profiles (team_name, player_name)")
    print("✅ Индекс готов")
except Exception as e:
    print(f"⚠️ Индекс: {e}")

conn.close()

# 3. Данные Шотландии
raw_data = """
John McGinn	MF	31	6	6	540	6.0	0	1	1	0	0	0	1	0	0.00	0.17	0.17	0.00	0.17	Matches
Scott McTominay	MF	29	6	6	539	6.0	2	1	3	2	0	0	0	0	0.33	0.17	0.50	0.33	0.50	Matches
Andrew Robertson	DF	31	6	6	539	6.0	0	2	2	0	0	0	0	0	0.00	0.33	0.33	0.00	0.33	Matches
Lewis Ferguson	MF	26	5	5	450	5.0	1	1	2	1	0	0	3	0	0.20	0.20	0.40	0.20	0.40	Matches
Che Adams	FW,MF	29	6	5	441	4.9	2	0	2	2	0	0	1	0	0.41	0.00	0.41	0.41	0.41	Matches
Ben Gannon-Doak	MF,FW	20	6	5	335	3.7	1	1	2	1	0	0	1	0	0.27	0.27	0.54	0.27	0.54	Matches
John Souttar	DF	29	5	4	379	4.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Angus Gunn	GK	30	4	4	360	4.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Grant Hanley	DF	34	4	4	344	3.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ryan Christie	MF,FW	30	5	4	325	3.6	2	0	2	2	0	0	2	0	0.55	0.00	0.55	0.55	0.55	Matches
Aaron Hickey	DF	23	5	4	289	3.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Scott McKenna	DF	29	5	3	287	3.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Billy Gilmour	MF	24	3	2	201	2.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Craig Gordon	GK	43	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lyndon Dykes	FW	30	6	2	173	1.9	1	0	1	1	0	0	0	0	0.52	0.00	0.52	0.52	0.52	Matches
Kenny McLean	MF	34	4	1	176	2.0	1	0	1	1	0	0	0	0	0.51	0.00	0.51	0.51	0.51	Matches
Anthony Ralston	DF	27	3	1	119	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Max Johnston	DF	22	2	1	94	1.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Jack Hendry	DF	30	1	1	71	0.8	0	1	1	0	0	0	0	0	0.00	1.27	1.27	0.00	1.27	Matches
Kieran Tierney	DF,MF	28	3	0	46	0.5	1	0	1	1	0	0	1	0	1.96	0.00	1.96	1.96	1.96	Matches
Lawrence Shankland	FW,MF	30	2	0	36	0.4	1	0	1	1	0	0	0	0	2.50	0.00	2.50	2.50	2.50	Matches
George Hirst	FW	26	2	0	11	0.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lennon Miller	MF	19	2	0	4	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kieron Bowie	FW,MF	23	1	0	1	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
"""

lines = raw_data.strip().split('\n')
players = []
for line in lines:
    parts = line.split('\t')
    if len(parts) < 9:
        continue
    try:
        name = parts[0].strip()
        if not name:
            continue
        pos = parts[1].split(',')[0].strip()
        age_text = parts[2].strip()
        if '-' in age_text:
            age = int(age_text.split('-')[0])
        else:
            age = int(age_text) if age_text.isdigit() else 25

        mp = int(parts[3]) if parts[3].isdigit() else 0
        starts = int(parts[4]) if parts[4].isdigit() else 0
        minutes = int(parts[5].replace(',', '')) if parts[5].replace(',', '').isdigit() else 0
        goals = int(parts[7]) if len(parts) > 7 and parts[7].isdigit() else 0
        assists = int(parts[8]) if len(parts) > 8 and parts[8].isdigit() else 0
    except (ValueError, IndexError):
        continue

    players.append({
        'name': name,
        'position': pos,
        'age': age,
        'appearances': mp,
        'starts': starts,
        'minutes': minutes,
        'goals': goals,
        'assists': assists
    })

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
now = datetime.now(timezone.utc).isoformat()
imported = 0

for p in players:
    pos_raw = p['position'].upper()
    if 'GK' in pos_raw: pos = 'GK'
    elif any(x in pos_raw for x in ['DF','CB','LB','RB','WB']): pos = 'DF'
    elif any(x in pos_raw for x in ['MF','CM','DM','AM']): pos = 'MF'
    else: pos = 'FW'

    rating = 6.5 + p['goals']*0.3 + p['assists']*0.2 + min(p['minutes']/1000, 2)*0.1
    rating = round(max(6.0, min(9.5, rating)), 2)
    att = rating*10 + p['goals']*2 + p['assists']
    def_ = rating*10
    match = (att + def_)/2

    cur.execute("""
        INSERT INTO player_profiles 
        (team_name, player_name, position, age, appearances, starts, minutes,
         rating, goals, assists, attack_utility, defense_utility, match_utility,
         source_provider, updated_at)
        VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        ON CONFLICT(team_name, player_name) DO UPDATE SET
            position=excluded.position, age=excluded.age,
            appearances=excluded.appearances, starts=excluded.starts,
            minutes=excluded.minutes, rating=excluded.rating,
            goals=excluded.goals, assists=excluded.assists,
            attack_utility=excluded.attack_utility,
            defense_utility=excluded.defense_utility,
            match_utility=excluded.match_utility,
            source_provider=excluded.source_provider,
            updated_at=excluded.updated_at
    """, ("Scotland", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Scotland")