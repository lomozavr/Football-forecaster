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

# 3. Данные Ганы
raw_data = """
Mohammed Kudus	MF,FW	25	10	9	799	8.9	2	2	4	2	0	0	1	0	0.23	0.23	0.45	0.23	0.45	Matches
Gideon Mensah	DF,MF	27	9	9	799	8.9	0	2	2	0	0	0	0	0	0.00	0.23	0.23	0.00	0.23	Matches
Jordan Ayew	FW,MF	34	10	9	760	8.4	7	7	14	5	2	2	1	0	0.83	0.83	1.66	0.59	1.42	Matches
Antoine Semenyo	FW,MF	26	10	9	688	7.6	1	0	1	1	0	0	0	0	0.13	0.00	0.13	0.13	0.13	Matches
Alexander Djiku	DF	31	7	7	626	7.0	2	0	2	2	0	0	0	0	0.29	0.00	0.29	0.29	0.29	Matches
Thomas Partey	MF	32	7	7	607	6.7	3	2	5	3	0	0	1	0	0.44	0.30	0.74	0.44	0.74	Matches
Mohammed Salisu	DF	26	8	7	596	6.6	2	0	2	2	0	0	1	0	0.30	0.00	0.30	0.30	0.30	Matches
Benjamin Asare	GK	33	6	6	540	6.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Salis Abdul Samed	MF	25	5	5	421	4.7	0	1	1	0	0	0	0	0	0.00	0.21	0.21	0.00	0.21	Matches
Iñaki Williams	MF	31	6	4	377	4.2	2	0	2	2	0	0	0	0	0.48	0.00	0.48	0.48	0.48	Matches
Alidu Seidu	DF,MF	25	4	4	288	3.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Caleb Yirenkyi	DF,MF	20	4	3	286	3.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Jonas Adjetey	DF	22	4	3	278	3.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Kwasi Sibo	MF	27	3	3	254	2.8	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Ernest Nuamah	MF,FW	22	5	2	196	2.2	2	1	3	2	0	0	0	0	0.92	0.46	1.38	0.92	1.38	Matches
Jerome Opoku	DF	27	5	2	194	2.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lawrence Ati-Zigi	GK	29	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Richard Ofori	GK	32	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nicholas Opoku	DF	28	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kingsley Schindler	MF,DF	32	2	2	180	2.0	0	1	1	0	0	0	0	0	0.00	0.50	0.50	0.00	0.50	Matches
Abdul Fatawu Issahaku	MF	21	4	2	163	1.8	1	1	2	1	0	0	0	0	0.55	0.55	1.10	0.55	1.10	Matches
Iddrisu Baba	MF	30	2	2	132	1.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Elisha Owusu	MF	28	4	1	139	1.5	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Denis Odoi	DF	37	2	1	135	1.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kamaldeen Sulemana	MF	23	5	1	131	1.5	1	0	1	1	0	0	1	0	0.69	0.00	0.69	0.69	0.69	Matches
Kasim Nuhu	DF	30	2	1	118	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Tariq Lamptey	MF	25	2	1	106	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ebenezer Annan	MF	23	2	1	101	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Francis Abu	MF	24	2	1	99	1.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Daniel Amartey	DF	31	1	1	62	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Ghana", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Ghana")