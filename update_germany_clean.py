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

# 3. Данные Германии
raw_data = """
Oliver Baumann	GK	35	6	6	540	6.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Florian Wirtz	MF,FW	22	6	6	525	5.8	1	2	3	1	0	0	0	0	0.17	0.34	0.51	0.17	0.51	Matches
Nick Woltemade	FW	23	6	6	479	5.3	4	1	5	4	0	0	0	0	0.75	0.19	0.94	0.75	0.94	Matches
Serge Gnabry	MF	30	6	6	433	4.8	3	1	4	3	0	0	0	0	0.62	0.21	0.83	0.62	0.83	Matches
David Raum	DF	27	6	5	467	5.2	1	2	3	1	0	0	0	0	0.19	0.39	0.58	0.19	0.58	Matches
Jonathan Tah	DF	29	6	5	447	5.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Leon Goretzka	MF	30	6	5	438	4.9	0	1	1	0	0	0	1	0	0.00	0.21	0.21	0.00	0.21	Matches
Joshua Kimmich	DF,MF	30	5	5	423	4.7	2	1	3	1	1	1	0	0	0.43	0.21	0.64	0.21	0.43	Matches
Aleksandar Pavlovic	MF	21	4	4	311	3.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nico Schlotterbeck	DF	26	3	3	198	2.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Waldemar Anton	DF	29	4	2	229	2.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Antonio Rüdiger	DF	32	2	2	171	1.9	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Leroy Sané	MF,FW	30	2	2	168	1.9	2	2	4	2	0	0	0	0	1.07	1.07	2.14	1.07	2.14	Matches
Karim Adeyemi	MF	24	3	2	148	1.6	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Ridle Baku	DF	27	4	1	148	1.6	1	1	2	1	0	0	0	0	0.61	0.61	1.22	0.61	1.22	Matches
Jamie Leweling	MF	24	2	1	102	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Robin Koch	DF	29	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Maximilian Mittelstädt	DF	28	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Pascal Groß	MF	34	1	1	65	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Angelo Stiller	MF	24	1	1	59	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nnamdi Collins	DF	22	1	1	45	0.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Felix Nmecha	MF	25	2	0	82	0.9	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Maximilian Beier	FW,MF	23	3	0	79	0.9	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nadiem Amiri	MF	29	2	0	61	0.7	1	0	1	1	0	0	0	0	1.48	0.00	1.48	1.48	1.48	Matches
Malick Thiaw	DF,MF	24	2	0	39	0.4	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Jonathan Burkardt	FW,MF	25	2	0	32	0.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nathaniel Brown	DF,MF	22	2	0	28	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kevin Schade	FW,MF	24	1	0	25	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Assan Ouedraogo	MF	19	1	0	14	0.2	1	0	1	1	0	0	0	0	6.43	0.00	6.43	6.43	6.43	Matches
Robert Andrich	DF,MF	31	1	0	4	0.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Finn Dahmen	GK	27	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Niclas Füllkrug	FW	32	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Said El Mala	MF	19	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Paul Nebel	FW,MF	23	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Alexander Nübel	GK	29	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Germany", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Germany")