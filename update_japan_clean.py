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

# 3. Данные Японии
raw_data = """
Zion Suzuki	GK	23	10	10	900	10.0	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ko Itakura	DF	29	11	10	891	9.9	1	0	1	1	0	0	0	0	0.10	0.00	0.10	0.10	0.10	Matches
Koki Machida	DF	28	11	10	870	9.7	0	1	1	0	0	0	1	0	0.00	0.10	0.10	0.00	0.10	Matches
Wataru Endo	MF	32	11	10	859	9.5	1	0	1	1	0	0	0	0	0.10	0.00	0.10	0.10	0.10	Matches
Ritsu Doan	MF,FW	27	12	10	721	8.0	3	3	6	3	0	0	0	0	0.37	0.37	0.75	0.37	0.75	Matches
Takumi Minamino	MF	31	12	10	699	7.8	4	2	6	4	0	0	1	0	0.52	0.26	0.77	0.52	0.77	Matches
Hidemasa Morita	MF	30	10	9	735	8.2	3	2	5	3	0	0	0	0	0.37	0.24	0.61	0.37	0.61	Matches
Ayase Ueda	FW	27	9	9	685	7.6	8	2	10	7	1	1	0	0	1.05	0.26	1.31	0.92	1.18	Matches
Daichi Kamada	MF	29	12	8	658	7.3	5	1	6	5	0	0	1	0	0.68	0.14	0.82	0.68	0.82	Matches
Takefusa Kubo	MF	24	11	8	653	7.3	4	8	12	4	0	0	1	0	0.55	1.10	1.65	0.55	1.65	Matches
Shogo Taniguchi	DF	34	8	7	602	6.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Ao Tanaka	MF	27	9	6	595	6.6	1	1	2	1	0	0	0	0	0.15	0.15	0.30	0.15	0.30	Matches
Kaoru Mitoma	MF	28	7	6	474	5.3	1	3	4	1	0	0	1	0	0.19	0.57	0.76	0.19	0.76	Matches
Hiroki Ito	DF	26	6	5	495	5.5	0	1	1	0	0	0	1	0	0.00	0.18	0.18	0.00	0.18	Matches
Keito Nakamura	MF,DF	25	10	4	417	4.6	2	1	3	2	0	0	0	0	0.43	0.22	0.65	0.43	0.65	Matches
Yukinari Sugawara	MF,DF	25	5	4	314	3.5	2	0	2	2	0	0	0	0	0.57	0.00	0.57	0.57	0.57	Matches
Kōki Ogawa	FW	28	8	3	316	3.5	6	1	7	6	0	0	0	0	1.71	0.28	1.99	1.71	1.99	Matches
Ayumu Seko	DF	25	4	3	315	3.5	0	0	0	0	0	0	1	0	0.00	0.00	0.00	0.00	0.00	Matches
Keisuke Ōsako	GK	26	3	3	245	2.7	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Junya Itō	MF	32	9	2	399	4.4	1	10	11	1	0	0	0	0	0.23	2.26	2.48	0.23	2.48	Matches
Daizen Maeda	MF,FW	28	7	2	298	3.3	1	0	1	1	0	0	1	0	0.30	0.00	0.30	0.30	0.30	Matches
Kōta Takai	DF	21	4	2	221	2.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Daiki Hashioka	DF	26	4	2	211	2.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kaishū Sano	MF	25	3	2	198	2.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Takehiro Tomiyasu	DF	27	2	2	165	1.8	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Yuki Soma	FW	28	3	1	148	1.6	1	1	2	0	1	1	0	0	0.61	0.61	1.22	0.00	0.61	Matches
Yuito Suzuki	MF	24	2	1	135	1.5	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Tsuyoshi Watanabe	DF	28	2	1	114	1.3	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Kosei Tani	GK	25	2	1	105	1.2	0	0	0	0	0	0	0	0	0.00	0.00	0.00	0.00	0.00	Matches
Shuto Machino	FW	26	3	1	103	1.1	1	2	3	1	0	0	0	0	0.87	1.75	2.62	0.87	2.62	Matches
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
    """, ("Japan", p['name'], pos, p['age'], p['appearances'], p['starts'],
          p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
          'clipboard', now))
    imported += 1

conn.commit()
conn.close()
print(f"✅ Обновлено {imported} игроков для Japan")