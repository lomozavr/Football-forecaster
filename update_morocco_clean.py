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

# 3. Данные Марокко
raw_data = """
Yassine Bounou	GK	34	8	8	720	8.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Nayef Aguerd	DF	29	7	7	630	7.0	1	2	3	1	0	0	1	0	0.14	0.29	0.43	0.14	0.43	Matches
Achraf Hakimi	DF	27	6	6	540	6.0	0	3	3	0	0	1	2	0	0.00	0.50	0.50	0.00	0.50	Matches
Sofyan Amrabat	MF	29	6	6	527	5.9	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Brahim Díaz	MF,FW	26	6	6	499	5.5	1	2	3	0	1	1	1	0	0.18	0.36	0.54	0.00	0.36	Matches
Eliesse Ben Seghir	MF,FW	20	7	6	394	4.4	1	1	2	1	0	0	1	0	0.23	0.23	0.46	0.23	0.46	Matches
Youssef En-Nesyri	FW	28	7	5	439	4.9	2	1	3	2	0	0	0	0	0.41	0.21	0.62	0.41	0.62	Matches
Jawad El Yamiq	DF	33	4	4	333	3.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Bilal El Khannouss	MF	21	7	3	330	3.7	1	0	1	1	0	0	0	0	0.27	0.00	0.27	0.27	0.27	Matches
Ismael Saibari	MF	25	6	3	308	3.4	3	0	3	3	0	0	0	0	0.88	0.00	0.88	0.88	0.88	Matches
Neil El Aynaoui	MF	24	3	3	270	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Noussair Mazraoui	DF	28	3	3	270	3.0	0	1	1	0	0	0	1	0	0.00	0.33	0.33	0.00	0.33	Matches
Youssef Belammari	DF	27	3	3	246	2.7	0	1	1	0	0	0	0	0	0.00	0.37	0.37	0.00	0.37	Matches
Azzedine Ounahi	MF	25	5	3	232	2.6	2	2	4	2	0	0	0	0	0.78	0.78	1.55	0.78	1.55	Matches
Hakim Ziyech	MF	32	3	3	210	2.3	2	0	2	1	1	1	1	0	0.86	0.00	0.86	0.43	0.43	Matches
Ayoub El Kaabi	FW	32	6	2	216	2.4	4	0	4	4	0	0	0	0	1.67	0.00	1.67	1.67	1.67	Matches
Adam Masina	DF	32	3	2	206	2.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Abde Ezzalzouli	MF	24	4	2	188	2.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Hamza Igamane	MF,FW	23	4	2	183	2.0	2	1	3	2	0	0	0	0	0.98	0.49	1.48	0.98	1.48	Matches
Yahya Attiat Allah	DF	30	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Romain Saïss	DF	35	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Soufiane Rahimi	MF	29	4	1	132	1.5	1	0	1	1	0	0	0	0	0.68	0.00	0.68	0.68	0.68	Matches
Amine Adli	MF	25	5	1	117	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Souffian El Karouani	DF	25	2	1	114	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Oussama El Azzouzi	MF	24	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Chadi Riad	DF	22	1	1	90	1.0	1	0	1	1	0	0	0	0	1.00	0.00	1.00	1.00	1.00	Matches
Mohamed Chibi	DF	33	1	1	89	1.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Amine Harit	MF	28	1	1	71	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ilias Akhomach	MF	21	2	0	57	0.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Oussama Targhalline	MF	23	3	0	24	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Morocco", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Morocco")