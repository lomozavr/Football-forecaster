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

# 3. Данные Австрии
raw_data = """
Nicolas Seiwald	MF	24	8	8	706	7.8	0	1	1	0	0	0	0	0	0.00	0.13	0.13	0.00	0.13	Matches
Marcel Sabitzer	MF	31	8	8	700	7.8	3	3	6	2	1	1	1	0	0.39	0.39	0.77	0.26	0.64	Matches
Konrad Laimer	MF,DF	28	8	8	675	7.5	2	1	3	2	0	0	1	0	0.27	0.13	0.40	0.27	0.40	Matches
Philipp Lienhart	DF	29	7	7	585	6.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Christoph Baumgartner	MF	26	7	7	558	6.2	1	0	1	1	0	0	1	0	0.16	0.00	0.16	0.16	0.16	Matches
Romano Schmid	MF	26	8	5	518	5.8	1	2	3	1	0	0	1	0	0.17	0.35	0.52	0.17	0.52	Matches
Alexander Schlager	GK	29	5	5	450	5.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Marko Arnautović	FW	36	7	5	426	4.7	8	1	9	7	1	2	0	0	1.69	0.21	1.90	1.48	1.69	Matches
Michael Gregoritsch	FW,MF	31	8	5	419	4.7	4	0	4	4	0	0	1	0	0.86	0.00	0.86	0.86	0.86	Matches
Phillipp Mwene	DF	32	5	5	402	4.5	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Stefan Posch	DF	28	7	4	416	4.6	2	2	4	2	0	0	2	0	0.43	0.43	0.87	0.43	0.87	Matches
David Alaba	DF	33	4	4	297	3.3	0	1	1	0	0	0	2	0	0.00	0.30	0.30	0.00	0.30	Matches
Xaver Schlager	MF	28	5	4	266	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kevin Danso	DF	27	6	3	327	3.6	0	2	2	0	0	0	0	0	0.00	0.55	0.55	0.00	0.55	Matches
Patrick Pentz	GK	29	3	3	225	2.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Patrick Wimmer	MF,DF	24	5	3	220	2.4	0	0	0	0	0	0	2	1	0.00	0.00	0.00	0.00	0.00	Matches
Marco Friedl	DF	27	3	1	124	1.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Alexander Prass	DF	24	3	1	117	1.3	0	1	1	0	0	0	0	0	0.00	0.77	0.77	0.00	0.77	Matches
Mathias Honsak	DF	29	1	1	90	1.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Maximilian Wöber	DF	27	1	1	68	0.8	0	1	1	0	0	0	0	0	0.00	1.32	1.32	0.00	1.32	Matches
Florian Grillitsch	DF,MF	30	5	0	85	0.9	0	1	1	0	0	0	1	0	0.00	1.06	1.06	0.00	1.06	Matches
Thierno Ballo	FW,MF	24	1	0	45	0.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Tobias Lawal	GK	25	1	0	45	0.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Leopold Querfeld	DF	22	1	0	45	0.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Raul Florucz	FW	24	2	0	33	0.4	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Marco Grüll	FW,MF	27	2	0	29	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Alessandro Schöpf	MF	31	3	0	28	0.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Nikolaus Wurmbrand	MF	20	2	0	20	0.2	1	1	2	1	0	0	0	0	4.50	4.50	9.00	4.50	9.00	Matches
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
    """, ("Austria", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Austria")