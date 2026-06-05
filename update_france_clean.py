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

# 3. Данные Франции
raw_data = """
Mike Maignan	GK	30	5	5	450	5.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Dayot Upamecano	DF	27	5	5	450	5.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Michael Olise	MF	24	5	5	425	4.7	2	0	2	2	0	0	0	0	0.42	0.00	0.42	0.42	0.42	Matches
Kylian Mbappé	FW	27	4	4	352	3.9	5	3	8	3	2	2	1	0	1.28	0.77	2.05	0.77	1.53	Matches
Manu Koné	MF	24	4	4	349	3.9	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Jules Koundé	DF	27	4	4	329	3.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lucas Digne	DF	32	3	3	270	3.0	0	1	1	0	0	0	0	0	0.00	0.33	0.33	0.00	0.33	Matches
Theo Hernández	DF	28	3	3	270	3.0	0	1	1	0	0	0	1	0	0.00	0.33	0.33	0.00	0.33	Matches
Ibrahima Konaté	DF	26	3	3	270	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
William Saliba	DF	24	3	3	270	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Bradley Barcola	MF	23	4	3	215	2.4	1	1	2	1	0	0	0	0	0.42	0.42	0.84	0.42	0.84	Matches
Malo Gusto	DF	22	5	2	211	2.3	0	2	2	0	0	0	0	0	0.00	0.85	0.85	0.00	0.85	Matches
Hugo Ekitike	MF,FW	23	6	2	204	2.3	1	2	3	1	0	0	0	0	0.44	0.88	1.32	0.44	1.32	Matches
Khéphren Thuram	MF	24	3	2	196	2.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jean-Philippe Mateta	FW	28	3	2	178	2.0	2	0	2	2	0	0	0	0	1.01	0.00	1.01	1.01	1.01	Matches
Aurélien Tchouaméni	MF	26	2	2	157	1.7	0	1	1	0	0	0	0	1	0.00	0.57	0.57	0.00	0.57	Matches
Christopher Nkunku	MF	28	4	2	148	1.6	1	0	1	1	0	0	0	0	0.61	0.00	0.61	0.61	0.61	Matches
Maghnes Akliouche	MF	23	5	1	133	1.5	1	1	2	1	0	0	0	0	0.68	0.68	1.35	0.68	1.35	Matches
Kingsley Coman	MF	29	3	1	123	1.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Adrien Rabiot	MF	30	3	1	105	1.2	1	0	1	1	0	0	1	0	0.86	0.00	0.86	0.86	0.86	Matches
Warren Zaïre-Emery	MF	19	2	1	101	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Florian Thauvin	MF	33	3	1	100	1.1	1	0	1	1	0	0	0	0	0.90	0.00	0.90	0.90	0.90	Matches
Rayan Cherki	MF	22	2	1	96	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Eduardo Camavinga	MF	23	2	1	95	1.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Lucas Chevalier	GK	24	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lucas Hernández	DF	29	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
N'Golo Kanté	MF	34	1	1	90	1.0	0	1	1	0	0	0	0	0	0.00	1.00	1.00	0.00	1.00	Matches
Marcus Thuram	MF	28	1	1	69	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Désiré Doué	MF	20	1	1	45	0.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ousmane Dembélé	FW,MF	28	1	0	36	0.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Benjamin Pavard	DF	29	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Brice Samba	GK	31	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("France", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для France")