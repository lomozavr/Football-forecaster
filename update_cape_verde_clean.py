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

# 3. Данные Кабо-Верде
raw_data = """
Vozinha	GK	39	10	10	900	10.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Pico	DF	33	9	9	810	9.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
João Paulo Fernandes	DF	27	8	7	620	6.9	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kevin Pina	MF	29	7	7	617	6.9	0	2	2	0	0	1	1	0	0.00	0.29	0.29	0.00	0.29	Matches
Jamiro Monteiro	MF,FW	32	10	7	604	6.7	2	1	3	2	0	0	0	0	0.30	0.15	0.45	0.30	0.45	Matches
Ryan Mendes	MF	36	9	7	576	6.4	1	1	2	1	0	0	1	0	0.16	0.16	0.31	0.16	0.31	Matches
Logan Costa	DF	24	6	6	540	6.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Steven Moreira	DF	31	6	6	540	6.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Yannick	MF	30	6	6	464	5.2	1	0	1	1	0	0	0	0	0.19	0.00	0.19	0.19	0.19	Matches
Diney	DF	31	5	5	450	5.0	2	1	3	2	0	0	1	0	0.40	0.20	0.60	0.40	0.60	Matches
Willy Semedo	MF,DF	31	8	5	435	4.8	2	0	2	2	0	0	1	0	0.41	0.00	0.41	0.41	0.41	Matches
Jovane Cabral	MF,FW	27	6	5	330	3.7	1	1	2	1	0	0	0	0	0.27	0.27	0.55	0.27	0.55	Matches
Dailon Livramento	FW	24	8	4	465	5.2	4	0	4	4	0	0	1	0	0.77	0.00	0.77	0.77	0.77	Matches
Bebé	FW,MF	35	4	4	294	3.3	0	1	1	0	0	0	0	0	0.00	0.31	0.31	0.00	0.31	Matches
Telmo Arcanjo	MF,FW	24	5	3	287	3.2	1	0	1	1	0	0	1	0	0.31	0.00	0.31	0.31	0.31	Matches
Deroy Duarte	MF	26	6	3	262	2.9	0	1	1	0	0	0	0	0	0.00	0.34	0.34	0.00	0.34	Matches
Garry Rodrigues	FW	35	5	3	252	2.8	0	1	1	0	0	0	0	0	0.00	0.36	0.36	0.00	0.36	Matches
Patrick Andrade	MF	32	4	2	216	2.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Wagner Pina	DF	23	2	2	180	2.0	0	1	1	0	0	0	0	0	0.00	0.50	0.50	0.00	0.50	Matches
Alessio da Cruz	FW	29	3	2	115	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Sidny Lopes Cabral	DF	23	2	1	117	1.3	1	1	2	1	0	0	0	0	0.77	0.77	1.54	0.77	1.54	Matches
Fabrício Garcia	DF	24	2	1	92	1.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Cuca	MF	35	2	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Jójó	DF	24	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kenny Rocha Santos	MF	26	1	1	60	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Leandro Andrade	FW	26	2	1	59	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Heriberto Tavares	FW	28	2	1	59	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Hélio Varela	FW	23	8	0	200	2.2	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Laros Duarte	MF	28	5	0	64	0.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nuno da Costa	FW,MF	34	1	0	27	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Cape Verde", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Cape Verde")