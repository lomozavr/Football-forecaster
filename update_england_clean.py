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

# 3. Данные Англии
raw_data = """
Harry Kane	FW	32	8	8	679	7.5	8	0	8	7	1	1	0	0	1.06	0.00	1.06	0.93	0.93	Matches
Jordan Pickford	GK	31	7	7	630	7.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Declan Rice	MF	27	8	7	502	5.6	1	4	5	1	0	0	0	0	0.18	0.72	0.90	0.18	0.90	Matches
Ezri Konsa	DF	28	7	6	555	6.2	1	0	1	1	0	0	1	0	0.16	0.00	0.16	0.16	0.16	Matches
Morgan Rogers	MF,DF	23	8	5	428	4.8	0	1	1	0	0	0	0	0	0.00	0.21	0.21	0.00	0.21	Matches
Reece James	DF	26	6	5	406	4.5	1	1	2	1	0	0	0	0	0.22	0.22	0.44	0.22	0.44	Matches
Dan Burn	DF	33	5	4	380	4.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Elliot Anderson	MF	23	5	4	370	4.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jude Bellingham	MF	22	5	4	354	3.9	0	1	1	0	0	0	2	0	0.00	0.25	0.25	0.00	0.25	Matches
Myles Lewis-Skelly	DF	19	4	4	347	3.9	1	0	1	1	0	0	0	0	0.26	0.00	0.26	0.26	0.26	Matches
Marcus Rashford	MF	28	7	4	340	3.8	1	1	2	0	1	1	0	0	0.26	0.26	0.53	0.00	0.26	Matches
Marc Guéhi	DF	25	3	3	255	2.8	1	1	2	1	0	0	0	0	0.35	0.35	0.71	0.35	0.71	Matches
Noni Madueke	MF	23	3	3	255	2.8	1	1	2	1	0	0	0	0	0.35	0.35	0.71	0.35	0.71	Matches
John Stones	DF	31	3	3	250	2.8	0	1	1	0	0	0	0	0	0.00	0.36	0.36	0.00	0.36	Matches
Eberechi Eze	MF,FW	27	6	2	252	2.8	3	0	3	3	0	0	0	0	1.07	0.00	1.07	1.07	1.07	Matches
Jarrod Bowen	MF,FW	29	5	2	197	2.2	0	1	1	0	0	0	0	0	0.00	0.46	0.46	0.00	0.46	Matches
Anthony Gordon	MF,FW	24	5	2	188	2.1	1	0	1	1	0	0	1	0	0.48	0.00	0.48	0.48	0.48	Matches
Nico O’Reilly	DF	20	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Bukayo Saka	MF,FW	24	3	2	178	2.0	1	1	2	1	0	0	0	0	0.51	0.51	1.01	0.51	1.01	Matches
Curtis Jones	MF	25	3	2	164	1.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Phil Foden	MF	25	4	1	152	1.7	0	1	1	0	0	0	0	0	0.00	0.59	0.59	0.00	0.59	Matches
Jordan Henderson	MF	35	6	1	152	1.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Djed Spence	DF	25	2	1	113	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Tino Livramento	DF	23	2	1	112	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kyle Walker	DF	35	2	1	102	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Dean Henderson	GK	28	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jarell Quansah	DF	23	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Adam Wharton	MF	21	2	1	80	0.9	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Cole Palmer	MF	23	1	1	64	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Trent Alexander-Arnold	DF,MF	27	1	0	26	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("England", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для England")