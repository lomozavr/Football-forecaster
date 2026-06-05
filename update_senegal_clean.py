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

# 3. Данные Сенегала
raw_data = """
Kalidou Koulibaly	DF	34	10	10	900	10.0	1	1	2	1	0	0	0	0	0.10	0.10	0.20	0.10	0.20	Matches
Edouard Mendy	GK	33	9	9	810	9.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Idrissa Gana Gueye	MF	36	9	9	757	8.4	0	1	1	0	0	0	1	0	0.00	0.12	0.12	0.00	0.12	Matches
Krépin Diatta	DF	26	8	8	692	7.7	0	2	2	0	0	0	0	0	0.00	0.26	0.26	0.00	0.26	Matches
Moussa Niakhate	DF	29	8	8	688	7.6	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Sadio Mané	FW,MF	33	8	8	638	7.1	5	1	6	4	1	1	2	0	0.71	0.14	0.85	0.56	0.71	Matches
Iliman Ndiaye	FW,MF	25	8	8	606	6.7	1	1	2	1	0	0	0	0	0.15	0.15	0.30	0.15	0.30	Matches
Pape Matar Sarr	MF	23	10	7	649	7.2	4	1	5	4	0	0	0	0	0.55	0.14	0.69	0.55	0.69	Matches
Ismaila Sarr	MF,FW	27	7	6	517	5.7	3	1	4	3	0	0	0	0	0.52	0.17	0.70	0.52	0.70	Matches
Lamine Camara	MF	22	8	5	444	4.9	1	0	1	1	0	0	0	0	0.20	0.00	0.20	0.20	0.20	Matches
El Hadji Malick Diouf	DF	21	4	4	360	4.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nicolas Jackson	FW	24	7	4	347	3.9	2	1	3	1	1	1	0	0	0.52	0.26	0.78	0.26	0.52	Matches
Habib Diallo	FW	30	5	4	327	3.6	2	3	5	2	0	0	0	0	0.55	0.83	1.38	0.55	1.38	Matches
Pape Gueye	MF	27	5	4	319	3.5	1	0	1	1	0	0	2	0	0.28	0.00	0.28	0.28	0.28	Matches
Abdoulaye Seck	DF	33	4	3	302	3.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Habib Diarra	MF	22	4	3	220	2.4	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Ismail Jakobs	DF	26	2	2	180	2.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Boulaye Dia	FW	29	3	2	168	1.9	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Antoine Mendy	DF	21	2	1	126	1.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Abdou Diallo	DF	29	2	1	108	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Assane Diao	FW	20	2	1	102	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mory Diaw	GK	32	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ilay Camara	DF	23	2	1	74	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Cheikhou Kouyaté	MF	36	1	1	64	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Pathé Ciss	DF,MF	31	7	0	113	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Cherif Ndiaye	FW,MF	30	5	0	81	0.9	1	0	1	1	0	0	0	0	1.11	0.00	1.11	1.11	1.11	Matches
Formose Mendy	DF	25	2	0	73	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Cheikh Tidiane Sabaly	FW,MF	26	4	0	54	0.6	0	2	2	0	0	0	0	0	0.00	3.33	3.33	0.00	3.33	Matches
Dion Lopy	MF	23	1	0	27	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Abdallah Sima	FW,MF	24	3	0	26	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Senegal", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Senegal")