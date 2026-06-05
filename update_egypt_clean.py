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

# 3. Данные Египта
raw_data = """
Mohamed Salah	MF,FW	33	9	9	806	9.0	9	3	12	7	2	2	0	0	1.00	0.33	1.34	0.78	1.12	Matches
Trézéguet	MF,DF	31	10	9	799	8.9	5	2	7	5	0	0	1	0	0.56	0.23	0.79	0.56	0.79	Matches
Mohamed El-Shenawy	GK	37	9	9	780	8.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohamed Hany	DF,MF	30	9	9	760	8.4	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Zizo	MF	30	10	9	669	7.4	2	1	3	2	0	0	0	0	0.27	0.13	0.40	0.27	0.40	Matches
Ramy Rabia	DF	32	8	8	720	8.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Marwan Attia	MF	27	8	7	618	6.9	0	2	2	0	0	0	4	0	0.00	0.29	0.29	0.00	0.29	Matches
Mostafa Mohamed	FW	28	10	7	522	5.8	1	2	3	1	0	0	1	0	0.17	0.34	0.52	0.17	0.52	Matches
Hamdy Fathy	MF,DF	31	8	6	546	6.1	0	1	1	0	0	0	2	0	0.00	0.16	0.16	0.00	0.16	Matches
Mohamed Hamdy	DF,MF	30	6	6	510	5.7	1	0	1	1	0	0	0	0	0.18	0.00	0.18	0.18	0.18	Matches
Mohamed Abdelmonem	DF	26	6	6	495	5.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Omar Marmoush	MF,FW	26	6	5	339	3.8	1	0	1	0	1	1	0	0	0.27	0.00	0.27	0.00	0.00	Matches
Ahmed Nabil Koka	MF	24	5	3	274	3.0	0	1	1	0	0	0	0	0	0.00	0.33	0.33	0.00	0.33	Matches
Osama Faisal	FW	25	4	2	234	2.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ibrahim Adel	MF	24	5	2	222	2.5	1	0	1	1	0	0	0	0	0.41	0.00	0.41	0.41	0.41	Matches
Khaled Sobhi	DF	30	3	2	187	2.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohamed Elneny	MF	33	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohanad Lasheen	MF	29	4	1	152	1.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ali Gabr	DF	37	2	1	135	1.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Omar Kamal	DF	32	3	1	114	1.3	0	1	1	0	0	0	1	0	0.00	0.79	0.79	0.00	0.79	Matches
Emam Ashour	MF	27	2	1	102	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ahmed Eid	MF	25	2	1	101	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ahmed Aboul-Fotouh	DF	27	1	1	90	1.0	0	2	2	0	0	0	0	0	0.00	2.00	2.00	0.00	2.00	Matches
Yasser Ibrahim	DF	32	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ahmed Samy	DF	33	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohamed Sobhy	GK	26	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ahmed Amin Ofaa	FW	29	2	0	73	0.8	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Mahmoud Saber	MF	24	4	0	48	0.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Akram Tawfik	MF	28	1	0	33	0.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mostafa Shobeir	GK	25	1	0	30	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Egypt", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Egypt")