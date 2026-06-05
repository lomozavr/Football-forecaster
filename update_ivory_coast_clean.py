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

# 3. Данные Кот-д'Ивуара
raw_data = """
Yahia Fofana	GK	25	9	9	810	9.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Franck Kessié	MF	29	10	9	781	8.7	2	2	4	2	0	0	1	0	0.23	0.23	0.46	0.23	0.46	Matches
Obite N'Dicka	DF	26	7	7	630	7.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ibrahim Sangaré	MF	28	7	6	451	5.0	2	0	2	1	1	1	0	0	0.40	0.00	0.40	0.20	0.20	Matches
Simon Adingra	MF,FW	24	10	5	484	5.4	2	3	5	2	0	0	1	0	0.37	0.56	0.93	0.37	0.93	Matches
Ghislain Konan	DF,MF	30	5	5	445	4.9	0	1	1	0	0	0	0	0	0.00	0.20	0.20	0.00	0.20	Matches
Seko Fofana	MF	30	6	5	423	4.7	3	1	4	3	0	0	0	0	0.64	0.21	0.85	0.64	0.85	Matches
Sébastien Haller	FW	31	8	5	419	4.7	2	1	3	1	1	1	0	0	0.43	0.21	0.64	0.21	0.43	Matches
Wilfried Singo	DF,MF	25	6	4	392	4.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Willy Boly	DF	34	4	4	360	4.0	0	2	2	0	0	0	0	0	0.00	0.50	0.50	0.00	0.50	Matches
Emmanuel Agbadou	DF	28	5	4	300	3.3	1	1	2	1	0	0	1	0	0.30	0.30	0.60	0.30	0.60	Matches
Evann Guessand	FW,MF	24	6	3	313	3.5	2	0	2	2	0	0	1	0	0.58	0.00	0.58	0.58	0.58	Matches
Oumar Diakité	FW	22	7	3	303	3.4	1	0	1	1	0	0	0	0	0.30	0.00	0.30	0.30	0.30	Matches
Jean-Philippe Gbamin	DF,MF	30	4	3	287	3.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Odilon Kossounou	DF	25	3	3	270	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Hassane Kamara	DF,MF	31	4	3	240	2.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Amad Diallo	MF	23	3	3	225	2.5	1	1	2	1	0	0	1	0	0.40	0.40	0.80	0.40	0.80	Matches
Nicolas Pépé	MF,FW	30	5	3	206	2.3	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Guéla Doué	MF,DF	23	3	2	221	2.5	0	1	1	0	0	0	0	0	0.00	0.41	0.41	0.00	0.41	Matches
Serge Aurier	DF	33	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jeremie Boga	MF,FW	29	3	2	175	1.9	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Luck Zogbé	DF	20	2	2	150	1.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Yan Diomandé	MF	19	2	2	139	1.5	2	0	2	2	0	0	0	0	1.29	0.00	1.29	1.29	1.29	Matches
Jean-Philippe Krasso	MF	28	3	1	132	1.5	1	1	2	0	1	1	0	0	0.68	0.68	1.36	0.00	0.68	Matches
Jean Seri	MF	34	4	1	120	1.3	0	1	1	0	0	0	0	0	0.00	0.75	0.75	0.00	0.75	Matches
Pacôme Zouzoua	MF	28	2	1	120	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Hamed Junior Traorè	MF	25	2	1	116	1.3	2	0	2	2	0	0	0	0	1.55	0.00	1.55	1.55	1.55	Matches
Karim Konaté	FW	21	2	1	116	1.3	2	2	4	1	1	1	1	0	1.55	1.55	3.10	0.78	2.33	Matches
Jean Thierry Lazare	MF	27	2	1	102	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Christopher Opéri	DF	28	3	1	98	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Ivory Coast", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Ivory Coast")