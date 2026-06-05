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

# 3. Данные Норвегии
raw_data = """
Sander Berge	MF	27	8	8	720	8.0	0	2	2	0	0	0	0	0	0.00	0.25	0.25	0.00	0.25	Matches
Ørjan Nyland	GK	35	8	8	720	8.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Julian Ryerson	DF,MF	28	8	8	720	8.0	1	4	5	1	0	0	0	0	0.12	0.50	0.62	0.12	0.62	Matches
Erling Haaland	FW	25	8	8	704	7.8	16	3	19	16	0	1	1	0	2.05	0.38	2.43	2.05	2.43	Matches
Kristoffer Ajer	DF	27	8	8	702	7.8	1	0	1	1	0	0	1	0	0.13	0.00	0.13	0.13	0.13	Matches
David Møller Wolfe	DF	23	8	8	679	7.5	1	2	3	1	0	0	1	0	0.13	0.27	0.40	0.13	0.40	Matches
Alexander Sørloth	FW,MF	30	8	8	583	6.5	5	2	7	5	0	0	1	0	0.77	0.31	1.08	0.77	1.08	Matches
Torbjørn Heggem	DF	27	8	7	664	7.4	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Antonio Nusa	MF,FW	20	6	6	472	5.2	2	3	5	2	0	0	0	0	0.38	0.57	0.95	0.38	0.95	Matches
Martin Ødegaard	MF	27	5	5	449	5.0	1	7	8	1	0	0	0	0	0.20	1.40	1.60	0.20	1.60	Matches
Patrick Berg	MF	28	7	4	358	4.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Oscar Bobb	MF	22	6	2	246	2.7	0	1	1	0	0	0	0	0	0.00	0.37	0.37	0.00	0.37	Matches
Andreas Schjelderup	MF	21	5	2	167	1.9	0	1	1	0	0	0	0	0	0.00	0.54	0.54	0.00	0.54	Matches
Morten Thorsby	MF	29	4	2	134	1.5	0	2	2	0	0	0	1	0	0.00	1.34	1.34	0.00	1.34	Matches
Thelo Aasgaard	MF	23	4	1	120	1.3	5	1	6	4	1	1	0	0	3.75	0.75	4.50	3.00	3.75	Matches
Kristian Thorstvedt	MF	26	2	1	91	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Leo Skiri Østigård	DF	26	5	1	78	0.9	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Felix Myhre	MF	26	1	1	63	0.7	1	1	2	1	0	0	0	0	1.43	1.43	2.86	1.43	2.86	Matches
Aron Dønnum	FW,MF	27	4	0	78	0.9	1	0	1	1	0	0	0	0	1.15	0.00	1.15	1.15	1.15	Matches
Jens Petter Hauge	DF,FW	26	2	0	46	0.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Lasse Berg Johnsen	MF	26	2	0	40	0.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jørgen Strand Larsen	FW	25	4	0	34	0.4	1	0	1	1	0	0	1	0	2.65	0.00	2.65	2.65	2.65	Matches
Fredrik André Bjørkan	DF	27	2	0	20	0.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Marcus Pedersen	DF,MF	25	2	0	17	0.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Erik Botheim	FW	26	1	0	13	0.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Aune Heggebø	FW	24	1	0	1	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Stian Rode Gregersen	DF,MF	30	1	0	1	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kristian Arnstad	FW,MF	22	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Mathias Dyngeland	GK	30	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jostein Gundersen	DF	29	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Andreas Hanche-Olsen	DF	29	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Eivind Helland	DF	20	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Sondre Langås	DF	24	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Egil Selvik	GK	28	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Sander Tangvik	GK	23	0	0	0	0.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Norway", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Norway")