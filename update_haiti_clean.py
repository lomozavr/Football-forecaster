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

# 3. Данные Гаити
raw_data = """
Ricardo Adé	DF	35	10	10	899	10.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Frantzdy Pierrot	FW	30	10	10	746	8.3	2	1	3	2	0	0	0	0	0.24	0.12	0.36	0.24	0.36	Matches
Carlens Arcus	DF	29	9	9	749	8.3	0	1	1	0	0	0	3	0	0.00	0.12	0.12	0.00	0.12	Matches
Danley Jean-Jacques	MF	25	9	8	755	8.4	2	3	5	2	0	0	2	0	0.24	0.36	0.60	0.24	0.60	Matches
Duke Lacroix	DF	32	8	8	720	8.0	1	2	3	1	0	0	0	0	0.12	0.25	0.37	0.12	0.37	Matches
Johny Placide	GK	38	8	8	720	8.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jean-Kevin Duverne	DF	28	7	7	630	7.0	1	0	1	1	0	0	0	0	0.14	0.00	0.14	0.14	0.14	Matches
Leverton Pierre	MF	27	9	6	594	6.6	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Jean-Ricner Bellegarde	MF	27	6	6	524	5.8	0	1	1	0	0	0	1	0	0.00	0.17	0.17	0.00	0.17	Matches
Duckens Nazon	FW	31	10	5	590	6.6	6	2	8	6	0	1	1	0	0.92	0.31	1.22	0.92	1.22	Matches
Louicius Deedson	FW,MF	24	10	5	424	4.7	4	0	4	4	0	0	0	0	0.85	0.00	0.85	0.85	0.85	Matches
Ruben Providence	MF	24	7	4	415	4.6	2	1	3	2	0	0	0	0	0.43	0.22	0.65	0.43	0.65	Matches
Josué Casimir	MF	24	4	4	320	3.6	0	1	1	0	0	0	0	0	0.00	0.28	0.28	0.00	0.28	Matches
Fafà Picault	MF,FW	34	4	4	304	3.4	0	1	1	0	0	0	0	0	0.00	0.30	0.30	0.00	0.30	Matches
Hannes Delcroix	DF	26	3	2	225	2.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Martin Expérience	DF	26	4	2	217	2.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Garven Metusala	DF	26	2	2	135	1.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Christopher Attys	MF	24	6	2	134	1.5	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Derrick Etienne	MF	29	3	2	132	1.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Carl Fred Sainté	MF	23	5	2	119	1.3	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Josué Duverger	GK	25	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Alexandre Pierre	GK	24	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Yassin Fortuné	FW	27	2	1	78	0.9	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Dany Jean	MF	23	2	1	54	0.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Belmar Joseph	MF	20	2	0	51	0.6	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Mikaël Cantave	MF	29	2	0	50	0.6	0	1	1	0	0	0	0	0	0.00	1.80	1.80	0.00	1.80	Matches
Wilguens Paugain	DF	24	1	0	45	0.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Bryan Labissiere	MF	28	1	0	28	0.3	1	0	1	1	0	0	0	0	3.21	0.00	3.21	3.21	3.21	Matches
Mondy Prunier	FW	26	2	0	22	0.2	1	0	1	1	0	0	0	0	4.09	0.00	4.09	4.09	4.09	Matches
Téo Michel	MF	21	2	0	19	0.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Haiti", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Haiti")