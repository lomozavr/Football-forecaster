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

# 3. Данные Боснии и Герцеговины
raw_data = """
Nikola Vasilj	GK	30	10	10	960	10.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Benjamin Tahirovic	MF	22	10	9	748	8.3	1	1	2	1	0	0	2	0	0.12	0.12	0.24	0.12	0.24	Matches
Edin Džeko	FW	39	9	8	715	7.9	6	0	6	6	0	0	2	0	0.76	0.00	0.76	0.76	0.76	Matches
Ivan Šunjić	MF	29	8	8	655	7.3	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Amar Dedić	DF,FW	23	8	7	679	7.5	0	2	2	0	0	0	2	0	0.00	0.27	0.27	0.00	0.27	Matches
Ermedin Demirović	FW	27	7	7	655	7.3	1	0	1	1	0	0	1	0	0.14	0.00	0.14	0.14	0.14	Matches
Tarik Muharemovic	DF	22	7	6	645	7.2	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Nikola Katić	DF	29	7	6	612	6.8	1	0	1	1	0	0	3	0	0.15	0.00	0.15	0.15	0.15	Matches
Amar Memić	MF,DF	25	9	6	579	6.4	0	2	2	0	0	0	1	0	0.00	0.31	0.31	0.00	0.31	Matches
Arjan Malic	DF,FW	20	5	5	330	3.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Armin Gigovic	MF,FW	23	8	5	325	3.6	1	0	1	1	0	0	1	0	0.28	0.00	0.28	0.28	0.28	Matches
Esmir Bajraktarevic	MF	20	7	4	510	5.7	1	1	2	1	0	0	0	0	0.18	0.18	0.35	0.18	0.35	Matches
Adrian Leon Barišić	DF	24	4	4	296	3.3	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Sead Kolašinac	DF	32	4	4	286	3.2	0	1	1	0	0	0	2	0	0.00	0.31	0.31	0.00	0.31	Matches
Dženis Burnić	DF,MF	27	8	3	406	4.5	0	1	1	0	0	0	2	0	0.00	0.22	0.22	0.00	0.22	Matches
Stjepan Radeljić	DF	28	3	3	270	3.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Haris Hajradinović	MF,FW	31	3	3	222	2.5	1	1	2	1	0	0	0	0	0.41	0.41	0.81	0.41	0.81	Matches
Kerim Alajbegović	MF,FW	18	7	2	359	4.0	1	1	2	1	0	0	1	0	0.25	0.25	0.50	0.25	0.50	Matches
Ivan Bašić	MF	23	7	2	288	3.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Samed Baždar	MF,FW	22	7	2	224	2.5	1	0	1	1	0	0	0	0	0.40	0.00	0.40	0.40	0.40	Matches
Nihad Mujakić	DF	27	4	2	169	1.9	1	0	1	1	0	0	2	0	0.53	0.00	0.53	0.53	0.53	Matches
Haris Tabakovic	FW	31	4	1	200	2.2	3	0	3	3	0	0	0	0	1.35	0.00	1.35	1.35	1.35	Matches
Jusuf Gazibegović	DF	25	2	1	123	1.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Dennis Hadzikadunic	DF	27	1	1	90	1.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Emir Karic	DF	28	1	1	70	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Dario Šarić	MF	28	2	0	58	0.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Amir Hadžiahmetović	MF	28	4	0	51	0.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Eman Košpo	DF	18	1	0	15	0.2	0	1	1	0	0	0	0	0	0.00	6.00	6.00	0.00	6.00	Matches
Ermin Bičakčić	DF	36	2	0	11	0.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nail Omerovic	DF,MF	23	1	0	8	0.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Bosnia and Herzegovina", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Bosnia and Herzegovina")