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

# 3. Данные Турции
raw_data = """
Abdülkerim Bardakcı	DF	31	7	7	630	7.0	0	1	1	0	0	0	1	0	0.00	0.14	0.14	0.00	0.14	Matches
Uğurcan Çakır	GK	29	7	7	630	7.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Kenan Yıldız	MF	20	7	7	580	6.4	3	0	3	3	0	0	1	0	0.47	0.00	0.47	0.47	0.47	Matches
Arda Güler	MF	20	7	7	568	6.3	1	4	5	1	0	0	1	0	0.16	0.63	0.79	0.16	0.79	Matches
Kerem Aktürkoğlu	FW	27	7	7	563	6.3	3	0	3	3	0	0	3	0	0.48	0.00	0.48	0.48	0.48	Matches
Hakan Çalhanoğlu	MF	31	7	7	556	6.2	1	4	5	0	1	1	2	0	0.16	0.65	0.81	0.00	0.65	Matches
İsmail Yüksek	MF,DF	27	6	6	486	5.4	0	0	0	0	0	0	3	0	0.00	0.00	0.00	0.00	0.00	Matches
Merih Demiral	DF	27	6	6	480	5.3	2	0	2	2	0	0	1	0	0.37	0.00	0.37	0.37	0.37	Matches
Ferdi Kadioglu	DF,MF	26	8	5	455	5.1	1	0	1	1	0	0	0	0	0.20	0.00	0.20	0.20	0.20	Matches
Mert Müldür	DF	26	7	4	386	4.3	1	0	1	1	0	0	0	0	0.23	0.00	0.23	0.23	0.23	Matches
Zeki Çelik	DF,MF	28	5	4	356	4.0	1	0	1	1	0	0	1	0	0.25	0.00	0.25	0.25	0.25	Matches
Orkun Kökçü	MF	25	7	3	374	4.2	0	2	2	0	0	0	0	0	0.00	0.48	0.48	0.00	0.48	Matches
Eren Elmalı	DF	25	4	3	250	2.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Yunus Akgün	MF	25	3	3	177	2.0	1	1	2	1	0	0	0	0	0.51	0.51	1.02	0.51	1.02	Matches
Oğuz Aydın	MF	25	5	2	263	2.9	0	1	1	0	0	0	1	0	0.00	0.34	0.34	0.00	0.34	Matches
Samet Akaydın	DF	31	4	2	232	2.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Barış Alper Yılmaz	MF	25	5	2	217	2.4	0	0	0	0	0	0	0	1	0.00	0.00	0.00	0.00	0.00	Matches
Salih Özcan	MF	28	5	1	136	1.5	1	0	1	1	0	0	1	0	0.66	0.00	0.66	0.66	0.66	Matches
İrfan Kahveci	MF	30	4	1	102	1.1	1	0	1	1	0	0	1	0	0.88	0.00	0.88	0.88	0.88	Matches
Ozan Kabak	DF	25	2	1	91	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Altay Bayındır	GK	27	1	1	90	1.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Çağlar Söyüncü	DF	29	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Deniz Gül	FW	21	3	1	77	0.9	1	0	1	1	0	0	1	0	1.17	0.00	1.17	1.17	1.17	Matches
Yusuf Sari	MF	27	2	0	25	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Atakan Karazor	MF	29	2	0	23	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Can Uzun	MF	20	1	0	22	0.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kaan Ayhan	DF,MF	31	1	0	20	0.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mustafa Eskihellaç	DF,MF	28	1	0	13	0.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Yusuf Akçiçek	DF	20	1	0	8	0.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mert Günok	GK	36	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ahmed Kutucu	FW,MF	25	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
İsak Vural	MF	19	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Turkey", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Turkey")