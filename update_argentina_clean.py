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

# 3. Данные Аргентины
raw_data = """
Nicolás Otamendi	DF	37	17	17	1,452	16.1	3	0	3	3	0	0	2	1	0.19	0.00	0.19	0.19	0.19	Matches
Rodrigo De Paul	MF	31	17	17	1,353	15.0	0	1	1	0	0	0	2	0	0.00	0.07	0.07	0.00	0.07	Matches
Emiliano Martínez	GK	33	16	16	1,440	16.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Julián Álvarez	FW	26	18	16	1,325	14.7	4	3	7	4	0	0	1	0	0.27	0.20	0.48	0.27	0.48	Matches
Enzo Fernández	MF	25	15	15	1,267	14.1	2	3	5	2	0	0	2	1	0.14	0.21	0.36	0.14	0.36	Matches
Cristian Romero	DF	27	15	15	1,260	14.0	0	0	0	0	0	0	4	0	0.00	0.00	0.00	0.00	0.00	Matches
Nahuel Molina	DF	27	16	14	1,260	14.0	0	1	1	0	0	0	1	0	0.00	0.07	0.07	0.00	0.07	Matches
Nicolás Tagliafico	DF	33	15	14	1,246	13.8	1	1	2	1	0	0	3	0	0.07	0.07	0.14	0.07	0.14	Matches
Alexis Mac Allister	MF	27	14	13	1,041	11.6	2	0	2	2	0	0	1	0	0.17	0.00	0.17	0.17	0.17	Matches
Lionel Messi	FW,MF	38	12	10	944	10.5	8	3	11	8	0	0	0	0	0.76	0.29	1.05	0.76	1.05	Matches
Lautaro Martínez	FW	28	14	8	738	8.2	4	1	5	4	0	0	2	0	0.49	0.12	0.61	0.49	0.61	Matches
Nicolás González	FW,MF	27	12	8	721	8.0	2	2	4	2	0	0	0	1	0.25	0.25	0.50	0.25	0.50	Matches
Leandro Paredes	MF	31	14	6	552	6.1	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Thiago Almada	MF,FW	24	7	6	476	5.3	3	2	5	3	0	0	1	0	0.57	0.38	0.95	0.57	0.95	Matches
Gonzalo Montiel	DF	29	6	4	278	3.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Leonardo Balerdi	DF	27	7	3	330	3.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Giuliano Simeone	MF	23	7	3	276	3.1	1	0	1	1	0	0	0	0	0.33	0.00	0.33	0.33	0.33	Matches
Giovani Lo Celso	MF	29	9	2	251	2.8	0	2	2	0	0	0	1	0	0.00	0.72	0.72	0.00	0.72	Matches
Gerónimo Rulli	GK	33	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lisandro Martínez	DF	28	3	2	159	1.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Exequiel Palacios	MF	27	9	1	210	2.3	0	3	3	0	0	0	1	0	0.00	1.29	1.29	0.00	1.29	Matches
Ángel Di María	FW	37	4	1	170	1.9	0	2	2	0	0	0	0	0	0.00	1.06	1.06	0.00	1.06	Matches
Germán Pezzella	DF	34	2	1	135	1.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Marcos Acuña	DF	34	5	1	128	1.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Facundo Medina	DF	26	4	1	105	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nicolás Paz	MF	21	4	1	99	1.1	0	1	1	0	0	0	0	0	0.00	0.91	0.91	0.00	0.91	Matches
Franco Mastantuono	MF	18	3	1	98	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Juan Foyth	DF	28	3	0	73	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lucas Martínez Quarta	DF,MF	29	1	0	57	0.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Alejandro Garnacho	MF	21	3	0	45	0.5	0	1	1	0	0	0	0	0	0.00	2.00	2.00	0.00	2.00	Matches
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
    """, ("Argentina", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Argentina")