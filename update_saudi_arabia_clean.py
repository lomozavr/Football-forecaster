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

# 3. Данные Саудовской Аравии
raw_data = """
Salem Al-Dawsari	MF,FW	34	14	14	1,240	13.8	2	1	3	2	0	3	0	0	0.15	0.07	0.22	0.15	0.22	Matches
Firas Al-Buraikan	FW	25	15	14	1,116	12.4	5	0	5	4	1	1	0	0	0.40	0.00	0.40	0.32	0.32	Matches
Hassan Al Tambakti	DF	26	14	13	1,188	13.2	0	0	0	0	0	0	3	0	0.00	0.00	0.00	0.00	0.00	Matches
Musab Al Juwayr	MF	22	14	11	852	9.5	3	3	6	3	0	0	0	0	0.32	0.32	0.63	0.32	0.63	Matches
Saud Abdulhamid	MF,DF	26	14	10	977	10.9	0	2	2	0	0	0	4	0	0.00	0.18	0.18	0.00	0.18	Matches
Ali Lajami	DF	29	10	9	822	9.1	1	0	1	1	0	0	1	0	0.11	0.00	0.11	0.11	0.11	Matches
Nasser Al-Dawsari	MF	27	12	9	791	8.8	0	1	1	0	0	0	3	0	0.00	0.11	0.11	0.00	0.11	Matches
Hassan Kadesh	DF,MF	33	11	9	780	8.7	2	0	2	2	0	0	0	0	0.23	0.00	0.23	0.23	0.23	Matches
Mohammed Al-Owais	GK	34	8	8	664	7.4	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohamed Kanno	MF	31	10	8	622	6.9	0	1	1	0	0	0	3	2	0.00	0.14	0.14	0.00	0.14	Matches
Ali Al-Bulaihi	DF	36	7	7	630	7.0	0	0	0	0	0	0	4	0	0.00	0.00	0.00	0.00	0.00	Matches
Nawaf Al Aqidi	GK	25	6	6	540	6.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ayman Yahya	FW,MF	24	7	6	438	4.9	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Faisal Al Ghamdi	MF	24	10	5	486	5.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nawaf Boushal	DF	26	6	5	468	5.2	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Ahmed Al-Kassar	GK	34	5	4	416	4.6	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Marwan Al Sahafi	FW,MF	21	8	4	388	4.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Awn Al Saluli	DF	27	7	4	375	4.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mukhtar Ali	MF	28	6	4	372	4.1	0	1	1	0	0	0	0	0	0.00	0.24	0.24	0.00	0.24	Matches
Abdullah Al-Khaibari	MF	29	7	4	360	4.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Saleh Al-Shehri	FW	32	10	4	346	3.8	4	0	4	3	1	1	0	0	1.04	0.00	1.04	0.78	0.78	Matches
Abdulellah Al-Malki	MF	31	5	4	316	3.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Abdullah Radif	FW	23	10	3	378	4.2	1	0	1	1	0	0	2	0	0.24	0.00	0.24	0.24	0.24	Matches
Jehad Thakri	DF	24	3	3	270	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Moteb Al-Harbi	MF,DF	25	4	3	232	2.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Rayan Hamidou	DF	23	3	3	225	2.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Abdulrahman Ghareeb	FW	28	8	2	264	2.9	1	1	2	1	0	0	0	0	0.34	0.34	0.68	0.34	0.68	Matches
Ziyad Al Johani	MF	24	4	2	212	2.4	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Ali Majrashi	DF	26	3	2	196	2.2	0	1	1	0	0	0	0	0	0.00	0.46	0.46	0.00	0.46	Matches
Abbas Al Hassan	MF	21	4	2	182	2.0	0	1	1	0	0	0	0	0	0.00	0.49	0.49	0.00	0.49	Matches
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
    """, ("Saudi Arabia", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Saudi Arabia")