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

# 3. Данные Катара
raw_data = """
Akram Afif	MF,FW	29	16	16	1,383	15.4	4	11	15	3	1	1	1	0	0.26	0.72	0.98	0.20	0.91	Matches
Meshaal Barsham	GK	27	13	13	1,149	12.8	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Almoez Ali	FW	29	14	13	1,091	12.1	12	1	13	10	2	2	3	0	0.99	0.08	1.07	0.82	0.91	Matches
Ahmed Fathy	MF	33	13	12	945	10.5	0	0	0	0	0	0	3	0	0.00	0.00	0.00	0.00	0.00	Matches
Lucas Mendes	DF	35	13	11	981	10.9	1	1	2	1	0	0	0	1	0.09	0.09	0.18	0.09	0.18	Matches
Homam Ahmed	DF,MF	26	13	9	822	9.1	0	4	4	0	0	0	1	0	0.00	0.44	0.44	0.00	0.44	Matches
Ró-Ró	DF	35	9	9	780	8.7	2	0	2	2	0	0	1	0	0.23	0.00	0.23	0.23	0.23	Matches
Tarek Salman	DF	28	11	9	757	8.4	0	0	0	0	0	0	3	1	0.00	0.00	0.00	0.00	0.00	Matches
Boualem Khoukhi	DF	35	9	9	709	7.9	1	1	2	1	0	0	1	0	0.13	0.13	0.25	0.13	0.25	Matches
Jassem Gaber	MF	23	10	6	577	6.4	0	1	1	0	0	0	0	0	0.00	0.16	0.16	0.00	0.16	Matches
Edmilson Junior	MF	31	9	6	506	5.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ahmed Al Ganehi	MF,FW	25	10	6	449	5.0	1	0	1	1	0	0	2	0	0.20	0.00	0.20	0.20	0.20	Matches
Ibrahim Al Hassan	MF,FW	20	8	6	442	4.9	2	1	3	2	0	0	1	0	0.41	0.20	0.61	0.41	0.61	Matches
Mostafa Meshaal	MF	24	8	5	531	5.9	2	1	3	2	0	0	0	0	0.34	0.17	0.51	0.34	0.51	Matches
Ahmed Al Rawi	FW	21	8	4	466	5.2	3	0	3	3	0	0	2	0	0.58	0.00	0.58	0.58	0.58	Matches
Abdulaziz Hatem	MF	35	9	4	461	5.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Mohammed Waad	MF,DF	26	8	4	362	4.0	0	1	1	0	0	0	1	0	0.00	0.25	0.25	0.00	0.25	Matches
Assim Madibo	MF	29	4	4	342	3.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ismaeel Mohammad	DF,MF	35	9	3	460	5.1	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Karim Boudiaf	MF	35	4	3	255	2.8	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Abdurahman Mostafa	MF	28	6	2	224	2.5	0	1	1	0	0	0	0	0	0.00	0.40	0.40	0.00	0.40	Matches
Ahmed Suhail	DF	26	3	2	209	2.3	1	0	1	1	0	0	0	0	0.43	0.00	0.43	0.43	0.43	Matches
Abdelkarim Hassan	DF	32	3	2	198	2.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Bassam Al-Rawi	MF,DF	28	4	2	197	2.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Abdalla Yousif	DF	23	3	2	188	2.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mahmoud Abunada	GK	25	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Yousef Aymen	DF	26	2	2	180	2.0	1	0	1	1	0	0	0	0	0.50	0.00	0.50	0.50	0.50	Matches
Mohamed Manai	MF,FW	23	3	2	180	2.0	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Sultan Al-Brake	DF	29	2	2	175	1.9	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Murad Naji Hussein	MF	34	2	2	165	1.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Qatar", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Qatar")