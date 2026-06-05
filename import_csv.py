import csv
import sqlite3
import os
from datetime import datetime, timezone

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')
CSV_PATH = os.path.join(PROJECT_ROOT, 'teams_data.csv')

MIN_PLAYERS_PER_TEAM = 11
FILLER_RATING = 6.3

def normalize_position(pos):
    """Приводит разные варианты позиций к стандартному формату"""
    pos = pos.strip().upper()
    if pos in ['GK', 'GOALKEEPER', 'G']:
        return 'GK'
    elif pos in ['DF', 'DEFENDER', 'D', 'DEF']:
        return 'DF'
    elif pos in ['MF', 'MIDFIELDER', 'M', 'MID']:
        return 'MF'
    elif pos in ['FW', 'FORWARD', 'F', 'ATTACKER', 'ATT', 'ST']:
        return 'FW'
    else:
        return 'UNK'

def import_data():
    if not os.path.exists(CSV_PATH):
        print(f"❌ ОШИБКА: Файл не найден: {CSV_PATH}")
        return
    
    print(f"📂 Читаем файл: {CSV_PATH}")
    
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS player_profiles (
            team_name TEXT NOT NULL, player_name TEXT NOT NULL,
            position TEXT NOT NULL, age INTEGER,
            appearances REAL NOT NULL DEFAULT 0, starts REAL NOT NULL DEFAULT 0,
            minutes REAL NOT NULL DEFAULT 0, rating REAL NOT NULL DEFAULT 0,
            goals REAL NOT NULL DEFAULT 0, assists REAL NOT NULL DEFAULT 0,
            shots REAL NOT NULL DEFAULT 0, key_passes REAL NOT NULL DEFAULT 0,
            tackles REAL NOT NULL DEFAULT 0, interceptions REAL NOT NULL DEFAULT 0,
            clean_sheets REAL NOT NULL DEFAULT 0, availability REAL NOT NULL DEFAULT 1,
            selection_score REAL NOT NULL DEFAULT 0, attack_utility REAL NOT NULL DEFAULT 0,
            defense_utility REAL NOT NULL DEFAULT 0, match_utility REAL NOT NULL DEFAULT 0,
            source_provider TEXT NOT NULL, updated_at TEXT NOT NULL,
            PRIMARY KEY (team_name, player_name)
        )
    """)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS team_profiles (
            team_name TEXT PRIMARY KEY, source_provider TEXT NOT NULL,
            attack_strength REAL NOT NULL DEFAULT 50,
            defense_strength REAL NOT NULL DEFAULT 50,
            form_strength REAL NOT NULL DEFAULT 50,
            updated_at TEXT NOT NULL
        )
    """)
    
    cursor.execute("DELETE FROM player_profiles")
    cursor.execute("DELETE FROM team_profiles")
    
    # 1. Читаем CSV
    team_players = {}
    with open(CSV_PATH, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            team = row['team'].strip()
            if team not in team_players:
                team_players[team] = []
            team_players[team].append(row)
    
    # 2. Добавляем заглушек для команд с малым составом
    for team, players in team_players.items():
        if len(players) < MIN_PLAYERS_PER_TEAM:
            needed = MIN_PLAYERS_PER_TEAM - len(players)
            filler_positions = ['GK', 'DF', 'DF', 'DF', 'DF', 'MF', 'MF', 'MF', 'FW', 'FW']
            for i in range(needed):
                pos = filler_positions[i % len(filler_positions)]
                players.append({
                    'team': team,
                    'player_name': f"{team} Reserve {i+1}",
                    'position': pos,
                    'age': '24',
                    'rating': str(FILLER_RATING)
                })
            print(f"   ⚠️  {team}: добавлено {needed} резервистов (рейтинг {FILLER_RATING})")
    
    # 3. Сохраняем игроков
    now = datetime.now(timezone.utc).isoformat()
    players_count = 0
    team_stats = {}
    
    for team, players in team_players.items():
        team_stats[team] = {'att': [], 'def': [], 'form': []}
        
        for row in players:
            name = row['player_name'].strip()
            pos_raw = row['position'].strip()
            pos = normalize_position(pos_raw)  # НОРМАЛИЗАЦИЯ!
            age = int(row['age'])
            rating = float(row['rating'])
            
            # Расчёт attack/defense utility по НОРМАЛИЗОВАННОЙ позиции
            if pos == 'GK':
                apps, starts, mins, goals, assists = 10.0, 9.0, 810.0, 0.0, 0.0
                tackles, intercepts, clean_sheets = 0.5, 0.2, 4.0
                att_util = rating * 5
                def_util = rating * 14
            elif pos == 'DF':
                apps, starts, mins, goals, assists = 10.0, 9.0, 810.0, 0.2, 0.3
                tackles, intercepts, clean_sheets = 3.5, 2.5, 4.0
                att_util = rating * 7
                def_util = rating * 13
            elif pos == 'MF':
                apps, starts, mins, goals, assists = 10.0, 8.0, 750.0, 0.5, 1.0
                tackles, intercepts, clean_sheets = 2.0, 1.5, 0.0
                att_util = rating * 10
                def_util = rating * 10
            elif pos == 'FW':
                apps, starts, mins, goals, assists = 10.0, 8.0, 700.0, 1.2, 0.6
                tackles, intercepts, clean_sheets = 0.8, 0.5, 0.0
                att_util = rating * 14
                def_util = rating * 5
            else:  # UNK
                att_util = rating * 8
                def_util = rating * 8
                apps, starts, mins, goals, assists = 10.0, 8.0, 720.0, 0.5, 0.5
                tackles, intercepts, clean_sheets = 1.5, 1.0, 1.0
            
            sel_score = rating * 10
            match_util = (att_util + def_util) / 2
            
            cursor.execute("""
                INSERT OR REPLACE INTO player_profiles 
                (team_name, player_name, position, age, appearances, starts, minutes, rating,
                 goals, assists, shots, key_passes, tackles, interceptions, clean_sheets,
                 availability, selection_score, attack_utility, defense_utility, match_utility,
                 source_provider, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (team, name, pos, age, apps, starts, mins, rating, goals, assists, 
                  2.5, 1.5, tackles, intercepts, clean_sheets, 1.0, sel_score, att_util, 
                  def_util, match_util, 'local_csv', now))
            players_count += 1
            
            team_stats[team]['att'].append(att_util)
            team_stats[team]['def'].append(def_util)
            team_stats[team]['form'].append(match_util)

    # 4. Считаем силу команды
    for team, stats in team_stats.items():
        sorted_att = sorted(stats['att'], reverse=True)[:11]
        sorted_def = sorted(stats['def'], reverse=True)[:11]
        sorted_form = sorted(stats['form'], reverse=True)[:11]
        
        avg_att = sum(sorted_att) / len(sorted_att) if sorted_att else 50
        avg_def = sum(sorted_def) / len(sorted_def) if sorted_def else 50
        avg_form = sum(sorted_form) / len(sorted_form) if sorted_form else 50
        
        cursor.execute("""
            INSERT OR REPLACE INTO team_profiles 
            (team_name, source_provider, attack_strength, defense_strength, form_strength, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (team, 'local_csv', avg_att, avg_def, avg_form, now))

    conn.commit()
    conn.close()
    
    print(f"\n✅ ДАННЫЕ УСПЕШНО ЗАГРУЖЕНЫ!")
    print(f"   Игроков добавлено: {players_count}")
    print(f"   Команд обработано: {len(team_stats)}")
    print(f"\n   Теперь запустите сервер: python WEB\\app.py")

if __name__ == "__main__":
    import_data()