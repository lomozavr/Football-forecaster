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

# 3. Данные Уругвая
raw_data = """
Federico Valverde	MF	27	15	14	1,286	14.3	2	0	2	2	0	0	3	0	0.14	0.00	0.14	0.14	0.14	Matches
Manuel Ugarte	MF	24	16	14	1,265	14.1	1	0	1	1	0	0	4	0	0.07	0.00	0.07	0.07	0.07	Matches
Sergio Rochet	GK	32	14	14	1,260	14.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Maximiliano Araújo	MF,FW	25	15	14	1,170	13.0	0	4	4	0	0	0	0	0	0.00	0.31	0.31	0.00	0.31	Matches
Facundo Pellistri	FW,MF	24	17	14	1,165	12.9	0	2	2	0	0	0	0	0	0.00	0.15	0.15	0.00	0.15	Matches
Nahitan Nández	DF,MF	30	13	12	1,045	11.6	0	0	0	0	0	0	6	0	0.00	0.00	0.00	0.00	0.00	Matches
Darwin Núñez	FW	26	13	12	969	10.8	5	2	7	4	1	1	1	0	0.46	0.19	0.65	0.37	0.56	Matches
Sebastián Cáceres	DF	26	12	11	916	10.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Mathías Olivera	DF	28	12	10	885	9.8	1	1	2	1	0	0	4	0	0.10	0.10	0.20	0.10	0.20	Matches
José María Giménez	DF	31	9	8	765	8.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Rodrigo Bentancur	MF	28	9	8	732	8.1	0	1	1	0	0	0	4	0	0.00	0.12	0.12	0.00	0.12	Matches
Ronald Araújo	DF	26	8	8	720	8.0	1	0	1	1	0	0	2	0	0.12	0.00	0.12	0.12	0.12	Matches
Nicolás De La Cruz	MF	28	8	6	567	6.3	3	3	6	3	0	0	1	0	0.48	0.48	0.95	0.48	0.95	Matches
Guillermo Varela	DF	32	8	6	498	5.5	0	1	1	0	0	0	1	0	0.00	0.18	0.18	0.00	0.18	Matches
Giorgian De Arrascaeta	MF	31	8	6	462	5.1	2	0	2	2	0	0	0	0	0.39	0.00	0.39	0.39	0.39	Matches
Cristian Olivera	FW,MF	23	9	5	488	5.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Rodrigo Aguirre	FW,MF	31	7	5	430	4.8	3	1	4	3	0	0	1	0	0.63	0.21	0.84	0.63	0.84	Matches
Brian Rodríguez	MF,FW	25	8	5	430	4.8	0	1	1	0	0	0	1	0	0.00	0.21	0.21	0.00	0.21	Matches
Matías Viña	DF	28	6	5	412	4.6	0	1	1	0	0	0	2	0	0.00	0.22	0.22	0.00	0.22	Matches
Joaquín Piquerez	DF	27	7	4	367	4.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Santiago Mele	GK	28	4	4	360	4.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Santiago Bueno	DF	27	4	3	315	3.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Marcelo Saracchi	DF	27	5	2	189	2.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lucas Olaza	DF	31	2	2	166	1.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nicolas Marichal	DF	24	2	1	131	1.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Luis Suárez	FW	39	2	1	108	1.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Nicolas Fonseca	MF	27	4	1	106	1.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Emiliano Martínez	MF	26	2	1	102	1.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Federico Viñas	FW	27	5	1	91	1.0	1	0	1	1	0	0	0	0	0.99	0.00	0.99	0.99	0.99	Matches
Agustín Canobbio	MF	27	3	1	76	0.8	1	0	1	1	0	0	0	0	1.18	0.00	1.18	1.18	1.18	Matches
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
    """, ("Uruguay", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Uruguay")