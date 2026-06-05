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

# 3. Данные Кюрасао
raw_data = """
Eloy Room	GK	36	10	10	900	10.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Juninho Bacuna	MF,FW	28	10	10	827	9.2	3	2	5	3	0	0	1	0	0.33	0.22	0.54	0.33	0.54	Matches
Sherel Floranus	DF,MF	27	9	9	798	8.9	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Leandro Bacuna	MF	34	9	9	784	8.7	1	3	4	0	1	1	1	0	0.11	0.34	0.46	0.00	0.34	Matches
Juriën Gaari	DF	32	9	7	642	7.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Kenji Gorré	FW,MF	31	8	7	630	7.0	3	3	6	3	0	0	0	0	0.43	0.43	0.86	0.43	0.86	Matches
Livano Comenencia	MF	21	8	7	527	5.9	1	1	2	1	0	0	1	0	0.17	0.17	0.34	0.17	0.34	Matches
Roshon van Eijma	DF	27	7	6	541	6.0	1	0	1	1	0	0	0	0	0.17	0.00	0.17	0.17	0.17	Matches
Shurandy Sambo	DF,MF	24	6	6	540	6.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jearl Margaritha	FW,MF	25	8	6	511	5.7	1	3	4	1	0	0	0	0	0.18	0.53	0.70	0.18	0.70	Matches
Joshua Brenet	DF,MF	31	6	5	468	5.2	0	2	2	0	0	0	0	0	0.00	0.38	0.38	0.00	0.38	Matches
Armando Obispo	DF	26	4	4	342	3.8	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Gervane Kastaneer	FW	29	6	4	224	2.5	5	0	5	5	0	0	2	0	2.01	0.00	2.01	2.01	2.01	Matches
Jürgen Locadia	FW	32	7	3	398	4.4	0	2	2	0	0	0	0	0	0.00	0.45	0.45	0.00	0.45	Matches
Jeremy Antonisse	FW	23	7	3	286	3.2	1	1	2	1	0	0	1	0	0.31	0.31	0.63	0.31	0.63	Matches
Sontje Hansen	FW	23	3	3	215	2.4	1	0	1	1	0	0	1	0	0.42	0.00	0.42	0.42	0.42	Matches
Godfried Roemeratoe	MF	26	8	2	217	2.4	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Rangelo Janga	FW	33	2	2	155	1.7	3	0	3	2	1	1	0	0	1.74	0.00	1.74	1.16	1.16	Matches
Riechedly Bazoer	DF	29	2	2	143	1.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Tahith Chong	MF	26	2	1	116	1.3	2	1	3	2	0	0	0	0	1.55	0.78	2.33	1.55	2.33	Matches
Cuco Martina	DF	36	3	1	112	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nathan Markelo	DF	27	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Brandley Kuwas	MF	33	3	1	62	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Xander Severina	FW	24	2	1	51	0.6	1	0	1	1	0	0	0	0	1.76	0.00	1.76	1.76	1.76	Matches
Kevin Felida	MF	26	3	0	75	0.8	1	0	1	1	0	0	0	0	1.20	0.00	1.20	1.20	1.20	Matches
Tyrese Noslin	MF	23	3	0	65	0.7	1	0	1	1	0	0	0	0	1.38	0.00	1.38	1.38	1.38	Matches
Rayvien Rosario	MF	21	2	0	57	0.6	0	2	2	0	0	0	0	0	0.00	3.16	3.16	0.00	3.16	Matches
Ar'jany Martha	DF,FW	22	2	0	51	0.6	1	0	1	1	0	0	0	0	1.76	0.00	1.76	1.76	1.76	Matches
Jordi Paulina	FW	21	2	0	46	0.5	2	0	2	1	1	1	0	0	3.91	0.00	3.91	1.96	1.96	Matches
Joshua Zimmerman	MF	24	2	0	27	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Curacao", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Curacao")