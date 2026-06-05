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

# 3. Данные Чехии
raw_data = """
Tomáš Souček	MF	30	10	9	892	9.9	2	1	3	2	0	0	0	0	0.20	0.10	0.30	0.20	0.30	Matches
Matej Kovar	GK	25	9	9	870	9.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ladislav Krejčí	DF	26	9	9	870	9.7	2	1	3	2	0	0	2	0	0.21	0.10	0.31	0.21	0.31	Matches
Vladimír Coufal	DF,MF	33	9	9	820	9.1	1	1	2	1	0	0	2	0	0.11	0.11	0.22	0.11	0.22	Matches
Pavel Šulc	MF,FW	25	9	9	764	8.5	2	1	3	2	0	0	0	0	0.24	0.12	0.35	0.24	0.35	Matches
Jaroslav Zelený	DF,MF	33	8	8	682	7.6	0	3	3	0	0	0	2	0	0.00	0.40	0.40	0.00	0.40	Matches
Patrik Schick	FW,MF	30	8	8	670	7.4	5	0	5	4	1	1	0	0	0.67	0.00	0.67	0.54	0.54	Matches
Lukáš Provod	MF	29	9	6	644	7.2	0	1	1	0	0	0	0	0	0.00	0.14	0.14	0.00	0.14	Matches
Lukáš Červ	MF	24	8	6	493	5.5	1	2	3	1	0	0	0	0	0.18	0.37	0.55	0.18	0.55	Matches
Václav Černý	MF,FW	28	7	5	443	4.9	2	2	4	2	0	0	0	0	0.41	0.41	0.81	0.41	0.81	Matches
Tomáš Holeš	DF	32	5	5	337	3.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Tomáš Chorý	FW	31	9	4	432	4.8	1	3	4	1	0	0	1	0	0.21	0.62	0.83	0.21	0.83	Matches
Robin Hranáč	DF	26	4	3	372	4.1	1	0	1	1	0	0	1	0	0.24	0.00	0.24	0.24	0.24	Matches
Vasil Kušej	MF	25	5	3	190	2.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
David Jurásek	MF,DF	25	3	2	216	2.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Martin Vitík	DF	23	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
David Doudera	MF,DF	27	4	2	153	1.7	1	1	2	1	0	0	0	0	0.59	0.59	1.18	0.59	1.18	Matches
Vladimír Darida	MF	35	2	2	104	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Štěpán Chaloupek	DF	22	3	1	218	2.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Michal Sadílek	MF	26	7	1	203	2.3	0	1	1	0	0	0	0	0	0.00	0.44	0.44	0.00	0.44	Matches
Adam Karabec	MF	22	3	1	173	1.9	2	0	2	2	0	0	0	0	1.04	0.00	1.04	1.04	1.04	Matches
David Zima	DF	25	2	1	158	1.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Václav Jemelka	DF	30	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jindřich Staněk	GK	29	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Michal Beran	MF	25	2	1	88	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Matěj Vydra	FW	33	2	1	74	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Adam Hložek	MF	23	1	1	27	0.3	1	0	1	1	0	0	0	0	3.33	0.00	3.33	3.33	3.33	Matches
Mojmír Chytil	FW	26	3	0	104	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Alex Král	MF	27	4	0	73	0.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jan Kliment	FW,MF	32	2	0	46	0.5	1	0	1	1	0	0	0	0	1.96	0.00	1.96	1.96	1.96	Matches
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
    """, ("Czech Republic", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Czech Republic")