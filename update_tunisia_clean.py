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

# 3. Данные Туниса
raw_data = """
Montassar Talbi	DF	27	10	10	900	10.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Ali Abdi	DF	32	8	8	718	8.0	1	3	4	0	1	1	0	0	0.13	0.38	0.50	0.00	0.38	Matches
Aïssa Laïdouni	MF	29	8	7	494	5.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Aymen Dahmen	GK	29	6	6	540	6.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Ellyes Skhiri	MF	30	6	5	495	5.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Naïm Sliti	MF,FW	33	8	5	465	5.2	0	3	3	0	0	0	1	0	0.00	0.58	0.58	0.00	0.58	Matches
Elias Achouri	MF,FW	26	6	5	451	5.0	1	0	1	0	1	1	0	0	0.20	0.00	0.20	0.00	0.00	Matches
Dylan Bronn	DF	30	5	5	450	5.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Yassine Meriah	DF	32	5	5	450	5.0	1	0	1	1	0	0	1	0	0.20	0.00	0.20	0.20	0.20	Matches
Hannibal Mejbri	MF	23	6	5	430	4.8	1	1	2	1	0	0	0	0	0.21	0.21	0.42	0.21	0.42	Matches
Hazem Mastouri	FW	28	6	5	393	4.4	2	1	3	2	0	0	0	0	0.46	0.23	0.69	0.46	0.69	Matches
Elias Saad	MF,FW	26	6	5	291	3.2	3	0	3	3	0	0	0	0	0.93	0.00	0.93	0.93	0.93	Matches
Bechir Ben Said	GK	33	4	4	360	4.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Yan Valery	DF	26	4	4	360	4.0	0	1	1	0	0	0	1	0	0.00	0.25	0.25	0.00	0.25	Matches
Ferjani Sassi	MF	33	6	4	347	3.9	2	0	2	2	0	0	2	0	0.52	0.00	0.52	0.52	0.52	Matches
Hamza Rafia	MF,FW	26	3	3	237	2.6	1	0	1	1	0	0	1	0	0.38	0.00	0.38	0.38	0.38	Matches
Mortadha Ben Ouanes	DF	31	4	2	217	2.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohamed Ali Ben Romdhane	MF	26	5	2	205	2.3	4	0	4	2	2	2	3	0	1.76	0.00	1.76	0.88	0.88	Matches
Haythem Jouini	FW	32	4	2	194	2.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Mahmoud Ghorbel	DF	22	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Wajdi Kechrida	DF	30	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Hamza Mathlouthi	DF	33	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Youssef Msakni	FW	35	2	2	179	2.0	2	0	2	1	1	1	0	0	1.01	0.00	1.01	0.50	0.50	Matches
Anis Ben Slimane	MF	24	2	2	133	1.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Sayfallah Ltaief	MF	25	6	1	240	2.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Ismaël Gharbi	MF	21	4	1	177	2.0	1	0	1	1	0	0	1	0	0.51	0.00	0.51	0.51	0.51	Matches
Firas Chaouat	FW	29	4	1	120	1.3	1	1	2	1	0	0	1	0	0.75	0.75	1.50	0.75	1.50	Matches
Nader Ghandri	MF	30	4	1	100	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Taha Yassine Khenissi	FW	34	1	1	89	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohamed Haj Mahmoud	MF	25	2	1	62	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Tunisia", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Tunisia")