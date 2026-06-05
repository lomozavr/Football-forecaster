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

# 3. Данные ДР Конго
raw_data = """
Cédric Bakambu	FW	34	1	1	120	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Chancel Mbemba	DF	31	1	1	120	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lionel Mpasi	GK	31	1	1	120	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Axel Tuanzebe	DF	28	1	1	120	1.3	1	0	1	1	0	0	0	0	0.75	0.00	0.75	0.75	0.75	Matches
Aaron Wan-Bissaka	DF	28	1	1	120	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Samuel Moutoussamy	MF	29	1	1	119	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Arthur Masuaku	DF	32	1	1	105	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Yoane Wissa	FW	29	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Noah Sadiki	MF	21	1	1	72	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nathanaël Mbuku	MF	23	1	1	66	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Meschak Elia	MF	28	1	1	57	0.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Theo Bongonda	FW,MF	30	1	0	63	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Edo Kayembe	MF	27	1	0	54	0.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ngal'Ayel Mukau	MF	21	1	0	48	0.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Brian Cipenga	MF	27	1	0	30	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Joris Kayembe	DF,FW	31	1	0	15	0.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Charles Pickel	DF,MF	28	1	0	1	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Simon Banza	FW,MF	29	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Rocky Bushiri	DF	26	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Matthieu Epolo	GK	21	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Timothy Fayulu	GK	26	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Steve Kapuadi	DF	27	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Fiston Mayele	FW	31	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("DR Congo", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для DR Congo")