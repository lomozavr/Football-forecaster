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

# 3. Данные Эквадора
raw_data = """
Willian Pacho	DF	24	18	18	1,620	18.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Moisés Caicedo	MF	24	16	16	1,399	15.5	0	3	3	0	0	0	5	1	0.00	0.19	0.19	0.00	0.19	Matches
Piero Hincapié	DF	24	14	14	1,203	13.4	0	0	0	0	0	0	2	1	0.00	0.00	0.00	0.00	0.00	Matches
Enner Valencia	FW	36	15	14	1,057	11.7	6	2	8	4	2	4	0	0	0.51	0.17	0.68	0.34	0.51	Matches
Pervis Estupiñán	DF,MF	28	13	13	1,118	12.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Hernán Galíndez	GK	38	12	12	1,080	12.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Alan Franco	MF	27	13	12	1,057	11.7	0	2	2	0	0	0	3	1	0.00	0.17	0.17	0.00	0.17	Matches
Félix Torres Caicedo	DF	29	15	11	1,052	11.7	2	0	2	2	0	0	1	0	0.17	0.00	0.17	0.17	0.17	Matches
Ángelo Preciado	MF,DF	27	13	9	812	9.0	0	0	0	0	0	0	3	0	0.00	0.00	0.00	0.00	0.00	Matches
Pedro Vite	MF	23	9	8	695	7.7	0	2	2	0	0	0	1	0	0.00	0.26	0.26	0.00	0.26	Matches
Joel Ordóñez	DF	21	8	8	691	7.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Kendry Páez	MF,FW	18	12	8	647	7.2	1	1	2	1	0	0	1	0	0.14	0.14	0.28	0.14	0.28	Matches
Gonzalo Plata	MF,FW	25	9	8	633	7.0	2	0	2	2	0	0	2	0	0.28	0.00	0.28	0.28	0.28	Matches
Kevin Rodríguez	FW	25	16	5	550	6.1	1	0	1	1	0	0	0	0	0.16	0.00	0.16	0.16	0.16	Matches
Carlos Gruezo	MF	30	7	4	487	5.4	0	0	0	0	0	0	3	0	0.00	0.00	0.00	0.00	0.00	Matches
Alan Minda	MF	22	8	4	312	3.5	1	0	1	1	0	0	0	0	0.29	0.00	0.29	0.29	0.29	Matches
Nilson Angulo	MF	22	4	4	306	3.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
John Yeboah	FW,MF	25	9	3	364	4.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Robert Arboleda	DF	34	3	3	249	2.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
José Cifuentes	MF	26	3	3	210	2.3	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Jhoanner Chávez	MF,DF	23	5	2	203	2.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Alexander Domínguez	GK	38	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Moisés Ramírez	GK	25	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Gonzalo Valle	GK	29	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Junior Sornoza	MF	32	2	2	141	1.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ángel Mena	MF	38	6	1	166	1.8	1	0	1	1	0	0	0	0	0.54	0.00	0.54	0.54	0.54	Matches
Julio Joao Ortíz	MF	29	5	1	151	1.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jhojan Julio	FW	27	4	1	125	1.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jordy Alcivar	MF	26	2	1	122	1.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jeremy Sarmiento	MF	23	3	1	113	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Ecuador", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Ecuador")