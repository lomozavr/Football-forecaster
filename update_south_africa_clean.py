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

# 3. Данные ЮАР
raw_data = """
Ronwen Williams	GK	34	10	10	900	10.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Teboho Mokoena	MF	29	9	9	801	8.9	0	0	0	0	0	0	3	0	0.00	0.00	0.00	0.00	0.00	Matches
Khuliso Mudau	DF	30	8	8	720	8.0	1	0	1	1	0	0	1	0	0.12	0.00	0.12	0.12	0.12	Matches
Aubrey Modiba	DF	30	7	7	623	6.9	0	1	1	0	0	0	1	0	0.00	0.14	0.14	0.00	0.14	Matches
Oswin Appollis	MF	24	8	5	489	5.4	2	4	6	2	0	0	0	0	0.37	0.74	1.10	0.37	1.10	Matches
Nkosinathi Sibisi	DF	30	6	5	480	5.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Siyabonga Ngezana	DF	28	5	5	450	5.0	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Lyle Foster	FW	25	6	5	442	4.9	2	1	3	2	0	0	1	0	0.41	0.20	0.61	0.41	0.61	Matches
Percy Tau	MF	31	5	5	422	4.7	1	0	1	1	0	0	0	0	0.21	0.00	0.21	0.21	0.21	Matches
Sphephelo Sithole	MF	26	5	5	389	4.3	0	2	2	0	0	0	0	0	0.00	0.46	0.46	0.00	0.46	Matches
Themba Zwane	MF,FW	36	4	4	346	3.8	1	0	1	1	0	0	0	0	0.26	0.00	0.26	0.26	0.26	Matches
Sipho Mbule	MF	27	4	4	334	3.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Thalente Mbatha	MF	25	5	3	284	3.2	1	0	1	1	0	0	1	0	0.32	0.00	0.32	0.32	0.32	Matches
Mbekezeli Mbokazi	DF	20	3	3	269	3.0	0	0	0	0	0	0	2	1	0.00	0.00	0.00	0.00	0.00	Matches
Mohau Nkota	MF	21	4	3	264	2.9	1	0	1	1	0	0	1	0	0.34	0.00	0.34	0.34	0.34	Matches
Mothobi Mvala	DF	31	3	3	240	2.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Elias Mokwana	MF	26	3	3	180	2.0	0	1	1	0	0	0	0	0	0.00	0.50	0.50	0.00	0.50	Matches
Bathusi Aubaas	MF	30	7	2	256	2.8	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Thapelo Morena	MF	32	6	2	251	2.8	2	0	2	2	0	0	0	0	0.72	0.00	0.72	0.72	0.72	Matches
Iqraam Rayners	FW	30	6	2	188	2.1	1	0	1	1	0	0	0	0	0.48	0.00	0.48	0.48	0.48	Matches
Fawaaz Basadien	DF	29	2	2	180	2.0	0	1	1	0	0	0	0	0	0.00	0.50	0.50	0.00	0.50	Matches
Siyanda Xulu	DF	34	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Relebohile Mofokeng	MF	21	3	2	158	1.8	1	0	1	1	0	0	0	0	0.57	0.00	0.57	0.57	0.57	Matches
Evidence Makgopa	FW	25	3	2	142	1.6	1	1	2	1	0	0	0	0	0.63	0.63	1.27	0.63	1.27	Matches
Bongokuhle Hlongwane	MF	25	2	2	130	1.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Zuko Mdunyelwa	DF	26	2	1	147	1.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Khulumani Ndamane	DF	21	2	1	128	1.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mihlali Mayambela	FW	29	2	1	101	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jayden Adams	MF	24	2	1	96	1.1	2	0	2	2	0	0	0	0	1.87	0.00	1.87	1.87	1.87	Matches
Samukele Kabini	DF	21	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("South Africa", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для South Africa")