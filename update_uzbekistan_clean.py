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

# 3. Данные Узбекистана
raw_data = """
Utkir Yusupov	GK	35	16	16	1,440	16.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Odiljon Xamrobekov	MF	29	16	16	1,421	15.8	0	1	1	0	0	0	2	0	0.00	0.06	0.06	0.00	0.06	Matches
Eldor Shomurodov	FW	30	15	15	1,194	13.3	5	5	10	5	0	1	1	0	0.38	0.38	0.75	0.38	0.75	Matches
Otabek Shukurov	MF	29	14	14	1,155	12.8	3	2	5	2	1	1	1	0	0.23	0.16	0.39	0.16	0.31	Matches
Xusniddin Aliqulov	DF	26	14	13	1,186	13.2	2	1	3	2	0	0	2	0	0.15	0.08	0.23	0.15	0.23	Matches
Jaloliddin Masharipov	FW,MF	32	14	13	1,120	12.4	1	4	5	1	0	0	3	0	0.08	0.32	0.40	0.08	0.40	Matches
Abdukodir Khusanov	DF	21	14	12	1,123	12.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Rustam Ashurmatov	DF	29	12	11	932	10.4	1	0	1	1	0	0	3	0	0.10	0.00	0.10	0.10	0.10	Matches
Xojiakbar Alijonov	MF,DF	28	12	10	907	10.1	1	1	2	1	0	0	0	0	0.10	0.10	0.20	0.10	0.20	Matches
Sherzod Nasrullayev	MF,DF	27	11	9	826	9.2	1	2	3	1	0	0	2	0	0.11	0.22	0.33	0.11	0.33	Matches
Farrukh Sayfiev	MF,DF	35	11	9	750	8.3	0	0	0	0	0	0	3	0	0.00	0.00	0.00	0.00	0.00	Matches
Abbosbek Fayzullayev	MF,FW	22	16	8	963	10.7	4	2	6	4	0	0	1	0	0.37	0.19	0.56	0.37	0.56	Matches
Umar Eshmurodov	DF	33	9	8	676	7.5	0	0	0	0	0	0	0	1	0.00	0.00	0.00	0.00	0.00	Matches
Oston Urunov	FW,MF	25	9	7	539	6.0	4	1	5	4	0	0	0	0	0.67	0.17	0.83	0.67	0.83	Matches
Aziz Turgʻunboyev	MF,FW	31	9	7	533	5.9	1	1	2	1	0	0	0	0	0.17	0.17	0.34	0.17	0.34	Matches
Abdulla Abdullayev	DF	28	8	3	273	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Xojimat Erkinov	FW	24	10	2	192	2.1	2	0	2	2	0	0	1	0	0.94	0.00	0.94	0.94	0.94	Matches
Akmal Mozgovoy	MF	25	5	2	188	2.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Bobir Abdixolikov	FW	28	6	1	137	1.5	0	1	1	0	0	0	1	0	0.00	0.66	0.66	0.00	0.66	Matches
Jamshid Iskanderov	FW,MF	32	4	0	80	0.9	0	2	2	0	0	0	0	0	0.00	2.25	2.25	0.00	2.25	Matches
Igor Sergeev	FW	32	3	0	45	0.5	2	0	2	2	0	0	0	0	4.00	0.00	4.00	4.00	4.00	Matches
Ruslanbek Jiyanov	FW	24	2	0	38	0.4	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Azizbek Amonov	FW	28	3	0	36	0.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ibrohimxalil Yoʻldoshev	DF	24	1	0	34	0.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Diyor Xolmatov	MF	23	3	0	22	0.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Abdurauf Boʻriyev	MF	23	3	0	17	0.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Zafarmurod Abdirahmatov	DF	22	1	0	3	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Aziz Gʻaniyev	MF	27	1	0	1	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Islom Tukhtakhodjaev	DF	36	1	0	1	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Umar Adhamzoda	DF	27	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Uzbekistan", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Uzbekistan")