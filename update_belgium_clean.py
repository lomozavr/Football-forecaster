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

# 3. Данные Бельгии
raw_data = """
Jeremy Doku	MF,FW	23	8	8	642	7.1	5	3	8	5	0	0	0	0	0.70	0.42	1.12	0.70	1.12	Matches
Arthur Theate	DF	25	8	6	588	6.5	1	0	1	1	0	0	1	0	0.15	0.00	0.15	0.15	0.15	Matches
Zeno Debast	DF	22	6	6	540	6.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nicolas Raskin	MF	24	7	6	533	5.9	1	0	1	1	0	0	1	0	0.17	0.00	0.17	0.17	0.17	Matches
Kevin De Bruyne	MF	34	6	6	463	5.1	6	1	7	4	2	2	1	0	1.17	0.19	1.36	0.78	0.97	Matches
Maxim De Cuyper	DF	25	7	6	414	4.6	2	2	4	2	0	0	1	0	0.43	0.43	0.87	0.43	0.87	Matches
Hans Vanaken	MF	33	7	5	424	4.7	2	1	3	2	0	0	0	0	0.42	0.21	0.64	0.42	0.64	Matches
Leandro Trossard	MF,FW	31	7	5	395	4.4	1	0	1	1	0	0	1	0	0.23	0.00	0.23	0.23	0.23	Matches
Thomas Meunier	DF	34	7	5	351	3.9	2	2	4	2	0	0	2	0	0.51	0.51	1.03	0.51	1.03	Matches
Timothy Castagne	DF	30	6	4	413	4.6	0	2	2	0	0	0	0	0	0.00	0.44	0.44	0.00	0.44	Matches
Youri Tielemans	MF	28	6	4	384	4.3	3	1	4	2	1	1	0	0	0.70	0.23	0.94	0.47	0.70	Matches
Thibaut Courtois	GK	33	4	4	360	4.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Charles De Ketelaere	FW	24	5	4	329	3.7	2	3	5	2	0	0	0	0	0.55	0.82	1.37	0.55	1.37	Matches
Alexis Saelemaekers	FW,MF	26	7	3	287	3.2	1	4	5	1	0	0	1	0	0.31	1.25	1.57	0.31	1.57	Matches
Amadou Onana	MF	24	5	3	281	3.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Matz Sels	GK	33	3	3	270	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Wout Faes	DF	27	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Romelu Lukaku	FW	32	2	2	171	1.9	1	0	1	0	1	1	0	0	0.53	0.00	0.53	0.00	0.00	Matches
Koni De Winter	DF	23	3	1	200	2.2	0	1	1	0	0	0	0	0	0.00	0.45	0.45	0.00	0.45	Matches
Loïs Openda	FW	25	5	1	152	1.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Malick Fofana	MF	20	4	1	145	1.6	1	0	1	1	0	0	0	0	0.62	0.00	0.62	0.62	0.62	Matches
Brandon Mechele	DF	33	2	1	100	1.1	1	0	1	1	0	0	0	0	0.90	0.00	0.90	0.90	0.90	Matches
Senne Lammens	GK	23	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Joaquin Seys	DF	20	2	1	82	0.9	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Dodi Lukebakio	FW,MF	28	2	0	49	0.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Axel Witsel	DF,MF	37	2	0	41	0.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Diego Moreira	MF	21	2	0	28	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Charles Vanhoutte	MF	27	1	0	6	0.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Romeo Vermant	FW	22	1	0	2	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Belgium", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Belgium")