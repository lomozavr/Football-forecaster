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

# 3. Данные Колумбии
raw_data = """
Luis Díaz	FW,MF	29	17	17	1,465	16.3	7	3	10	7	0	1	2	0	0.43	0.18	0.61	0.43	0.61	Matches
Jhon Arias	MF	28	17	15	1,139	12.7	0	2	2	0	0	0	3	0	0.00	0.16	0.16	0.00	0.16	Matches
Jhon Lucumí	DF	27	14	14	1,260	14.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Camilo Vargas	GK	36	14	14	1,256	14.0	0	0	0	0	0	0	3	1	0.00	0.00	0.00	0.00	0.00	Matches
James Rodríguez	MF,FW	34	18	14	1,239	13.8	3	7	10	2	1	1	0	0	0.22	0.51	0.73	0.15	0.65	Matches
Daniel Muñoz	DF	29	13	13	1,170	13.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Jefferson Lerma	MF	31	14	12	1,086	12.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Davinson Sánchez	DF	29	12	11	1,042	11.6	1	0	1	1	0	0	3	0	0.09	0.00	0.09	0.09	0.09	Matches
Richard Ríos	MF	25	15	10	986	11.0	0	1	1	0	0	0	1	0	0.00	0.09	0.09	0.00	0.09	Matches
Johan Mojica	DF	33	8	8	714	7.9	0	1	1	0	0	0	1	0	0.00	0.13	0.13	0.00	0.13	Matches
Kevin Castaño	MF	25	9	7	562	6.2	0	1	1	0	0	0	2	0	0.00	0.16	0.16	0.00	0.16	Matches
Rafael Borré	FW,MF	30	9	6	452	5.0	2	0	2	1	1	1	0	0	0.40	0.00	0.40	0.20	0.20	Matches
Mateus Uribe	MF	34	7	6	414	4.6	1	0	1	1	0	0	0	0	0.22	0.00	0.22	0.22	0.22	Matches
Jhon Córdoba	FW	32	10	5	510	5.7	2	0	2	2	0	0	3	0	0.35	0.00	0.35	0.35	0.35	Matches
Yerry Mina	DF	31	8	5	457	5.1	1	0	1	1	0	0	2	0	0.20	0.00	0.20	0.20	0.20	Matches
Deiver Machado	DF	32	5	5	405	4.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Jáder Durán	FW	22	10	4	445	4.9	2	1	3	2	0	0	5	0	0.40	0.20	0.61	0.40	0.61	Matches
Santiago Arias	DF	34	4	4	359	4.0	0	2	2	0	0	0	0	0	0.00	0.50	0.50	0.00	0.50	Matches
Carlos Cuesta	DF	26	5	4	331	3.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Cristian Borja	DF	32	4	3	313	3.5	0	1	1	0	0	0	0	0	0.00	0.29	0.29	0.00	0.29	Matches
Kevin Mier	GK	25	3	3	270	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jorge Carrascal	MF	27	7	2	220	2.4	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Juan Camilo Portilla	MF	27	5	2	194	2.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Yerson Mosquera	DF	24	4	2	175	1.9	1	0	1	1	0	0	1	0	0.51	0.00	0.51	0.51	0.51	Matches
Juan Quintero	MF	33	6	1	181	2.1	2	2	4	2	0	0	1	0	0.99	0.99	1.99	0.99	1.99	Matches
Jaminton Campaz	FW	25	5	1	154	1.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Luis Sinisterra	FW	26	6	1	139	1.5	1	1	2	1	0	0	1	0	0.65	0.65	1.29	0.65	1.29	Matches
Luis Suárez	FW	28	2	1	113	1.3	4	0	4	4	0	0	0	0	3.19	0.00	3.19	3.19	3.19	Matches
Wílmar Barrios	MF	32	3	1	99	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Willer Ditta	DF	29	2	1	95	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Colombia", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Colombia")