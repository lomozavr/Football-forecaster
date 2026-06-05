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

# 3. Данные Португалии
raw_data = """
Diogo Costa	GK	26	6	6	540	6.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Rúben Dias	DF	28	6	6	522	5.8	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Vitinha	MF,FW	25	6	6	482	5.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Bruno Fernandes	MF	31	5	5	391	4.3	3	0	3	1	2	2	2	0	0.69	0.00	0.69	0.23	0.23	Matches
Bernardo Silva	MF,FW	31	5	5	387	4.3	1	1	2	1	0	0	1	0	0.23	0.23	0.47	0.23	0.47	Matches
Cristiano Ronaldo	FW	40	5	5	367	4.1	5	0	5	4	1	2	0	1	1.23	0.00	1.23	0.98	0.98	Matches
Rúben Neves	MF	28	5	4	349	3.9	1	0	1	1	0	0	0	0	0.26	0.00	0.26	0.26	0.26	Matches
João Neves	MF,DF	21	4	4	335	3.7	3	0	3	3	0	0	1	0	0.81	0.00	0.81	0.81	0.81	Matches
Nuno Mendes	DF	23	4	4	322	3.6	0	1	1	0	0	0	0	0	0.00	0.28	0.28	0.00	0.28	Matches
João Cancelo	DF	31	4	4	285	3.2	2	2	4	2	0	0	1	0	0.63	0.63	1.26	0.63	1.26	Matches
Pedro Neto	MF	25	4	4	244	2.7	0	1	1	0	0	0	0	0	0.00	0.37	0.37	0.00	0.37	Matches
Gonçalo Inácio	DF	24	3	3	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Renato Veiga	DF	22	4	2	270	3.0	1	0	1	1	0	0	0	0	0.33	0.00	0.33	0.33	0.33	Matches
Nélson Semedo	DF	32	4	2	255	2.8	0	2	2	0	0	0	0	0	0.00	0.71	0.71	0.00	0.71	Matches
João Félix	FW	26	5	2	192	2.1	2	1	3	2	0	0	1	0	0.94	0.47	1.41	0.94	1.41	Matches
Diogo Dalot	DF	26	2	2	151	1.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Gonçalo Ramos	FW	24	6	1	159	1.8	1	1	2	1	0	0	0	0	0.57	0.57	1.13	0.57	1.13	Matches
Rafael Leão	MF	26	3	1	113	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Francisco Trincão	FW,MF	26	4	0	127	1.4	0	1	1	0	0	0	0	0	0.00	0.71	0.71	0.00	0.71	Matches
Francisco Conceição	MF	23	2	0	64	0.7	1	0	1	1	0	0	0	0	1.41	0.00	1.41	1.41	1.41	Matches
João Palhinha	MF	30	3	0	53	0.6	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Nuno Tavares	DF,MF	26	2	0	38	0.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Carlos Forbs	FW,MF	21	1	0	35	0.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Pedro Gonçalves	FW,MF	27	1	0	25	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Matheus Nunes	DF,MF	27	1	0	18	0.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
António Silva	DF	22	1	0	4	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Portugal", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Portugal")