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

# 3. Данные Хорватии
raw_data = """
Dominik Livaković	GK	31	7	7	630	7.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mario Pašalić	MF	30	7	7	495	5.5	1	1	2	1	0	0	1	0	0.18	0.18	0.36	0.18	0.36	Matches
Ivan Perišić	MF	36	8	6	552	6.1	4	4	8	3	1	1	0	0	0.65	0.65	1.30	0.49	1.14	Matches
Duje Ćaleta-Car	DF	29	6	6	491	5.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Petar Sučić	MF	22	6	6	474	5.3	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Andrej Kramarić	MF	34	8	5	521	5.8	6	1	7	6	0	0	1	0	1.04	0.17	1.21	1.04	1.21	Matches
Josip Šutalo	DF	25	5	4	405	4.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Luka Modrić	MF	40	8	4	399	4.4	1	2	3	0	1	1	0	0	0.23	0.45	0.68	0.00	0.45	Matches
Josip Stanišić	DF	25	5	4	379	4.2	0	2	2	0	0	0	0	0	0.00	0.47	0.47	0.00	0.47	Matches
Kristijan Jakić	DF,MF	28	5	4	360	4.0	2	0	2	2	0	0	0	0	0.50	0.00	0.50	0.50	0.50	Matches
Joško Gvardiol	DF	24	5	4	346	3.8	1	1	2	1	0	0	0	0	0.26	0.26	0.52	0.26	0.52	Matches
Ante Budimir	FW	34	5	4	260	2.9	2	1	3	1	1	1	0	0	0.69	0.35	1.04	0.35	0.69	Matches
Franjo Ivanović	FW,MF	22	7	3	311	3.5	2	1	3	2	0	0	1	0	0.58	0.29	0.87	0.58	0.87	Matches
Marin Pongračić	DF	28	4	3	284	3.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Toni Fruk	MF	24	5	2	252	2.8	1	0	1	1	0	0	0	0	0.36	0.00	0.36	0.36	0.36	Matches
Marco Pašalić	MF,DF	25	6	2	222	2.5	0	2	2	0	0	0	0	0	0.00	0.81	0.81	0.00	0.81	Matches
Lovro Majer	MF	28	3	2	201	2.2	0	3	3	0	0	1	0	0	0.00	1.34	1.34	0.00	1.34	Matches
Martin Baturina	MF	22	4	2	173	1.9	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nikola Moro	MF	27	4	2	155	1.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nikola Vlašić	MF	28	2	1	119	1.3	2	0	2	2	0	0	0	0	1.51	0.00	1.51	1.51	1.51	Matches
Luka Sučić	MF	23	2	1	108	1.2	1	0	1	1	0	0	0	0	0.83	0.00	0.83	0.83	0.83	Matches
Petar Musa	FW	27	2	1	105	1.2	1	0	1	1	0	0	0	0	0.86	0.00	0.86	0.86	0.86	Matches
Luka Vušković	DF	18	2	1	94	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Domagoj Bradarić	DF	26	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Martin Erlić	DF	28	1	1	90	1.0	1	0	1	1	0	0	0	0	1.00	0.00	1.00	1.00	1.00	Matches
Josip Juranović	DF	30	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Dominik Kotarski	GK	25	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Igor Matanović	FW	22	2	1	75	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mateo Kovačić	MF	31	1	1	68	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Borna Sosa	MF	28	1	1	50	0.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mislav Oršić	FW,MF	33	1	0	20	0.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ivan Smolčić	DF	25	1	0	11	0.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Croatia", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Croatia")