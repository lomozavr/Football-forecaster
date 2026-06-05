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

# 3. Данные Австралии
raw_data = """
Jackson Irvine	MF	32	14	14	1,172	13.0	3	1	4	3	0	0	1	0	0.23	0.08	0.31	0.23	0.31	Matches
Cameron Burgess	DF	30	12	12	1,035	11.5	0	1	1	0	0	0	1	0	0.00	0.09	0.09	0.00	0.09	Matches
Mathew Ryan	GK	33	11	11	990	11.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Harry Souttar	DF	27	11	11	990	11.0	2	0	2	2	0	0	1	0	0.18	0.00	0.18	0.18	0.18	Matches
Aziz Behich	MF,DF	35	14	10	943	10.5	1	0	1	1	0	0	0	0	0.10	0.00	0.10	0.10	0.10	Matches
Lewis Miller	MF,DF	25	10	9	786	8.7	2	1	3	2	0	0	0	0	0.23	0.11	0.34	0.23	0.34	Matches
Mitchell Duke	FW	35	13	9	737	8.2	3	1	4	3	0	0	0	0	0.37	0.12	0.49	0.37	0.49	Matches
Connor Metcalfe	MF,FW	26	9	8	664	7.4	1	2	3	1	0	0	1	0	0.14	0.27	0.41	0.14	0.41	Matches
Kye Rowles	DF	27	8	7	631	7.0	1	0	1	1	0	0	2	0	0.14	0.00	0.14	0.14	0.14	Matches
Craig Goodwin	MF,FW	34	9	7	581	6.5	3	6	9	3	0	0	2	0	0.46	0.93	1.39	0.46	1.39	Matches
Martin Boyle	FW,MF	32	7	7	442	4.9	2	2	4	1	1	1	1	0	0.41	0.41	0.81	0.20	0.61	Matches
Aiden O'Neill	MF	27	10	6	608	6.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kusini Yengi	FW	27	8	6	461	5.1	6	0	6	5	1	1	0	1	1.17	0.00	1.17	0.98	0.98	Matches
Jason Geria	DF	32	8	5	546	6.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Joe Gauci	GK	25	5	5	450	5.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Keanu Baccus	MF	27	6	5	405	4.5	1	0	1	1	0	0	4	0	0.22	0.00	0.22	0.22	0.22	Matches
Jordy Bos	DF	23	9	4	434	4.8	0	2	2	0	0	0	1	0	0.00	0.41	0.41	0.00	0.41	Matches
Riley McGree	MF	27	7	4	390	4.3	0	1	1	0	0	0	1	0	0.00	0.23	0.23	0.00	0.23	Matches
Alessandro Circati	DF	22	4	4	360	4.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Ajdin Hrustic	MF	29	7	4	308	3.4	0	1	1	0	0	0	0	0	0.00	0.29	0.29	0.00	0.29	Matches
Brandon Borrello	FW,MF	30	7	3	320	3.6	1	0	1	1	0	0	0	0	0.28	0.00	0.28	0.28	0.28	Matches
Miloš Degenek	DF	31	4	3	274	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Adam Taggart	FW	32	5	3	227	2.5	1	1	2	1	0	0	0	0	0.40	0.40	0.79	0.40	0.79	Matches
Nestory Irankunda	FW	19	5	3	220	2.4	1	0	1	0	1	1	0	0	0.41	0.00	0.41	0.00	0.00	Matches
Nishan Velupillay	FW	24	5	2	206	2.3	3	0	3	3	0	0	0	0	1.31	0.00	1.31	1.31	1.31	Matches
Gethin Jones	MF,DF	30	2	2	171	1.9	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ryan Teague	MF	24	3	2	135	1.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ryan Strain	DF	28	2	2	110	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Patrick Yazbek	MF	23	4	1	202	2.2	0	1	1	0	0	0	1	0	0.00	0.45	0.45	0.00	0.45	Matches
Anthony Cáceres	MF	33	4	1	117	1.3	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Australia", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Australia")