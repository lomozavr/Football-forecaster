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

# 3. Данные Парагвая
raw_data = """
Gustavo Gómez	DF	32	15	15	1,350	15.0	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Miguel Almirón	MF,FW	31	15	15	1,280	14.2	1	1	2	1	0	0	2	0	0.07	0.07	0.14	0.07	0.14	Matches
Omar Alderete	DF	29	14	14	1,208	13.4	2	0	2	2	0	0	2	0	0.15	0.00	0.15	0.15	0.15	Matches
Andrés Cubas	MF	29	13	13	1,123	12.5	0	0	0	0	0	0	4	0	0.00	0.00	0.00	0.00	0.00	Matches
Júnior Alonso	DF	32	12	12	1,060	11.8	1	1	2	1	0	0	4	0	0.08	0.08	0.17	0.08	0.17	Matches
Diego Gómez	MF	22	13	12	877	9.7	1	2	3	1	0	0	2	1	0.10	0.21	0.31	0.10	0.31	Matches
Gatito Fernández	GK	37	11	11	990	11.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Juan Cáceres	DF,MF	25	12	10	924	10.3	0	1	1	0	0	0	3	0	0.00	0.10	0.10	0.00	0.10	Matches
Ramón Sosa	MF,FW	26	17	9	852	9.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Julio Enciso	MF,FW	22	10	9	792	8.8	3	1	4	2	1	2	0	0	0.34	0.11	0.45	0.23	0.34	Matches
Mathías Villasanti	MF	29	15	8	739	8.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Fabián Balbuena	DF	34	9	8	731	8.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Antonio Sanabria	FW,MF	29	13	8	670	7.4	4	1	5	4	0	0	0	0	0.54	0.13	0.67	0.54	0.67	Matches
Carlos Coronel	GK	29	6	6	540	6.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Damián Bobadilla	MF	24	9	6	509	5.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Gabriel Ávalos	FW	35	11	4	411	4.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Matías Espinoza	DF,MF	28	4	4	360	4.0	0	1	1	0	0	0	0	0	0.00	0.25	0.25	0.00	0.25	Matches
Matías Galarza	MF	23	7	3	357	4.0	2	1	3	2	0	0	2	0	0.50	0.25	0.76	0.50	0.76	Matches
Gustavo Velásquez	DF	34	5	3	344	3.8	0	1	1	0	0	0	2	0	0.00	0.26	0.26	0.00	0.26	Matches
Robert Rojas	DF	29	5	3	259	2.9	0	0	0	0	0	0	0	1	0.00	0.00	0.00	0.00	0.00	Matches
Agustín Sández	DF,MF	25	4	3	222	2.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Isidro Pitta	FW	26	5	3	214	2.4	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Adam Bareiro	FW	29	3	3	208	2.3	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Alex Arce	FW	30	5	2	190	2.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Álvaro Campuzano	MF	30	3	2	166	1.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Matías Rojas	MF	30	3	2	132	1.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Ronaldo Martínez	FW	29	2	2	105	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kaku	MF	31	12	1	214	2.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ángel Romero	MF	33	7	1	143	1.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Richard Sánchez	MF	29	2	1	135	1.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Paraguay", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Paraguay")