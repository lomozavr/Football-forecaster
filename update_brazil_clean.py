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

# 3. Данные Бразилии
raw_data = """
Marquinhos	DF	31	18	17	1,515	16.8	1	0	1	1	0	0	0	0	0.06	0.00	0.06	0.06	0.06	Matches
Bruno Guimarães	MF	28	17	16	1,313	14.6	1	2	3	1	0	0	4	0	0.07	0.14	0.21	0.07	0.21	Matches
Gabriel Magalhães	DF	28	14	14	1,225	13.6	1	0	1	1	0	0	2	0	0.07	0.00	0.07	0.07	0.07	Matches
Raphinha	MF	29	13	12	1,051	11.7	5	2	7	2	3	3	4	0	0.43	0.17	0.60	0.17	0.34	Matches
Rodrygo	MF,FW	25	12	12	964	10.7	3	0	3	3	0	0	1	0	0.28	0.00	0.28	0.28	0.28	Matches
Vinicius Júnior	FW,MF	25	11	11	893	9.9	2	1	3	2	0	1	2	0	0.20	0.10	0.30	0.20	0.30	Matches
Alisson	GK	33	9	9	797	8.9	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ederson	GK	32	8	8	720	8.0	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Casemiro	MF	33	7	7	593	6.6	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Danilo	DF	34	8	7	577	6.4	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
André	MF	24	10	6	524	5.8	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Gerson	MF	28	10	5	479	5.3	1	0	1	1	0	0	0	0	0.19	0.00	0.19	0.19	0.19	Matches
Guilherme Arana	DF	28	6	5	446	5.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Vanderson	DF	24	6	5	442	4.9	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Richarlison	FW	28	8	5	385	4.3	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Gabriel Martinelli	MF	24	9	4	408	4.5	1	0	1	1	0	0	1	0	0.22	0.00	0.22	0.22	0.22	Matches
Lucas Paquetá	MF	28	7	4	334	3.7	1	1	2	1	0	0	3	0	0.27	0.27	0.54	0.27	0.54	Matches
Abner	DF	25	4	4	320	3.6	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Neymar	MF	33	4	4	313	3.5	2	3	5	2	0	1	1	0	0.58	0.86	1.44	0.58	1.44	Matches
Sávio	MF	21	6	4	309	3.4	0	1	1	0	0	0	0	0	0.00	0.29	0.29	0.00	0.29	Matches
Igor Jesus	FW	24	4	4	276	3.1	1	1	2	1	0	0	0	0	0.33	0.33	0.65	0.33	0.65	Matches
Alexsandro Ribeiro	DF	26	3	3	270	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Renan Lodi	DF	27	3	3	240	2.7	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Luiz Henrique	MF,FW	25	8	2	292	3.2	2	2	4	2	0	0	0	0	0.62	0.62	1.23	0.62	1.23	Matches
João Pedro	FW	24	5	2	268	3.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Matheus Cunha	MF	26	7	2	243	2.7	1	1	2	1	0	0	1	0	0.37	0.37	0.74	0.37	0.74	Matches
Gabriel Jesus	FW	28	5	2	241	2.7	0	0	0	0	0	0	2	0	0.00	0.00	0.00	0.00	0.00	Matches
Estêvão Willian	MF,FW	18	7	2	211	2.3	1	0	1	1	0	0	0	0	0.43	0.00	0.43	0.43	0.43	Matches
Wesley	DF	22	3	2	192	2.1	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Emerson	DF	27	2	2	180	2.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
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
    """, ("Brazil", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Brazil")