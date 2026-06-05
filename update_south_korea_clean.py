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

# 3. Данные Южной Кореи
raw_data = """
Hwang In-beom	MF	29	15	15	1,284	14.3	0	2	2	0	0	0	1	0	0.00	0.14	0.14	0.00	0.14	Matches
Jo Hyeon-woo	GK	34	13	13	1,170	13.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lee Kang-in	MF,FW	24	15	13	1,148	12.8	5	6	11	5	0	0	1	0	0.39	0.47	0.86	0.39	0.86	Matches
Lee Jae-sung	MF	33	16	13	1,055	11.7	5	3	8	5	0	0	1	0	0.43	0.26	0.68	0.43	0.68	Matches
Son Heung-min	MF,FW	33	13	12	1,064	11.8	10	4	14	8	2	2	0	0	0.85	0.34	1.18	0.68	1.02	Matches
Seol Young-woo	DF	27	14	12	1,048	11.6	0	2	2	0	0	0	1	0	0.00	0.17	0.17	0.00	0.17	Matches
Kim Min-jae	DF	29	10	10	900	10.0	0	1	1	0	0	0	0	0	0.00	0.10	0.10	0.00	0.10	Matches
Cho Yumin	DF	29	9	9	810	9.0	0	1	1	0	0	0	1	0	0.00	0.11	0.11	0.00	0.11	Matches
Park Yong-woo	MF	32	10	9	753	8.4	0	0	0	0	0	0	3	0	0.00	0.00	0.00	0.00	0.00	Matches
Hwang Hee-chan	MF,FW	30	11	8	603	6.7	4	0	4	4	0	0	0	0	0.60	0.00	0.60	0.60	0.60	Matches
Lee Myung-jae	DF	32	7	5	465	5.2	0	1	1	0	0	0	0	0	0.00	0.19	0.19	0.00	0.19	Matches
Kwon Kyung-won	DF	34	5	5	450	5.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Oh Sehun	FW	27	9	5	426	4.7	2	0	2	2	0	0	0	0	0.42	0.00	0.42	0.42	0.42	Matches
Joo Min-kyu	FW	35	9	5	351	3.9	2	3	5	2	0	0	0	0	0.51	0.77	1.28	0.51	1.28	Matches
Lee Taeseok	DF	23	5	4	373	4.1	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Kim Jin-su	DF	33	5	4	369	4.1	0	1	1	0	0	0	0	0	0.00	0.24	0.24	0.00	0.24	Matches
Jung Woo-young	MF	36	4	3	276	3.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Jung Seung-hyun	DF	31	3	3	270	3.0	1	0	1	1	0	0	0	0	0.33	0.00	0.33	0.33	0.33	Matches
Kim Young-gwon	DF	35	3	3	253	2.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Cho Gue-sung	FW	28	4	3	207	2.3	1	1	2	1	0	0	1	0	0.43	0.43	0.87	0.43	0.87	Matches
Paik Seung-ho	MF	28	6	3	189	2.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Bae Junho	MF	22	8	2	262	2.9	2	4	6	2	0	0	0	0	0.69	1.37	2.06	0.69	2.06	Matches
Kim Seung-gyu	GK	35	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lee Ki-je	DF	34	2	2	153	1.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Oh Hyeon-gyu	FW	24	9	1	240	2.7	4	0	4	4	0	0	1	0	1.50	0.00	1.50	1.50	1.50	Matches
Hwang Jaewon	DF	23	4	1	146	1.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Park Seungwook	DF	28	3	1	103	1.1	0	1	1	0	0	0	0	0	0.00	0.87	0.87	0.00	0.87	Matches
Jeong Woo-yeong	FW	26	3	1	96	1.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kim Moonhwan	DF	30	2	1	91	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lee Chang-keun	GK	32	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("South Korea", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для South Korea")