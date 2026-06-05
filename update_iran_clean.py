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

# 3. Данные Ирана
raw_data = """
Mehdi Taremi	MF,FW	33	15	15	1,329	14.8	10	7	17	8	2	3	0	0	0.68	0.47	1.15	0.54	1.02	Matches
Alireza Beiranvand	GK	33	13	13	1,170	13.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Shoja' Khalilzadeh	DF	36	13	13	1,131	12.6	0	0	0	0	0	0	1	1	0.00	0.00	0.00	0.00	0.00	Matches
Milad Mohammadi	DF	32	14	13	1,128	12.5	0	1	1	0	0	0	3	1	0.00	0.08	0.08	0.00	0.08	Matches
Saeid Ezatolahi	MF	29	13	12	1,051	11.7	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Sardar Azmoun	FW	31	13	12	983	10.9	8	5	13	8	0	0	1	0	0.73	0.46	1.19	0.73	1.19	Matches
Saman Ghoddos	MF	32	13	12	929	10.3	0	2	2	0	0	0	2	0	0.00	0.19	0.19	0.00	0.19	Matches
Hossein Kanaanizadegan	DF	31	10	9	847	9.4	2	1	3	2	0	0	2	0	0.21	0.11	0.32	0.21	0.32	Matches
Mohammad Mohebbi	MF,FW	27	9	9	725	8.1	6	1	7	6	0	0	2	0	0.74	0.12	0.87	0.74	0.87	Matches
Saleh Hardani	DF	27	11	8	739	8.2	1	1	2	1	0	0	1	1	0.12	0.12	0.24	0.12	0.24	Matches
Mehdi Ghaedi	MF	27	11	8	651	7.2	3	1	4	3	0	0	1	0	0.41	0.14	0.55	0.41	0.55	Matches
Alireza Jahanbakhsh	MF	32	10	7	646	7.2	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Omid Noorafkan	MF,DF	28	12	5	581	6.5	1	2	3	1	0	0	0	0	0.15	0.31	0.46	0.15	0.46	Matches
Ali Nemati	DF	29	8	5	505	5.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohammad Karimi	MF	29	7	4	289	3.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Aria Yousefi	DF	23	5	4	278	3.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Ali Gholizadeh	MF	29	8	3	282	3.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ramin Rezaeian	DF	35	3	3	270	3.0	2	0	2	2	0	0	1	0	0.67	0.00	0.67	0.67	0.67	Matches
Amin Hazbavi	DF	22	4	3	255	2.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohammed Ghorbani	MF,FW	24	7	2	248	2.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mehdi Torabi	MF	31	4	2	228	2.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Hossein Hosseini	GK	33	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Aref Aghasi	DF	29	2	2	176	2.0	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohammadmehdi Mohebi	MF,FW	25	2	2	152	1.7	1	1	2	1	0	0	0	0	0.59	0.59	1.18	0.59	1.18	Matches
Roozbeh Cheshmi	MF	32	4	1	179	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Amirhossein Hosseinzadeh	MF	25	4	1	95	1.1	1	0	1	1	0	0	0	0	0.95	0.00	0.95	0.95	0.95	Matches
Ehsan Hajsafi	DF	35	2	1	91	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Payam Niazmand	GK	30	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Abolfazl Jalali	DF	27	2	1	68	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mahdi Hashemnezhad	FW	24	1	1	55	0.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Iran", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Iran")