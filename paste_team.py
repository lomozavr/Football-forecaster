import pyperclip
import re
import sqlite3
import os
import sys
from datetime import datetime, timezone

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')

def parse_clipboard(team_name):
    raw = pyperclip.paste().strip()
    if not raw:
        print("❌ Буфер обмена пуст. Скопируйте таблицу с fbref.com.")
        return 0

    lines = raw.split('\n')
    players = []
    # пропускаем всё, что не строка с данными (ищем строки, начинающиеся с имени)
    data_re = re.compile(r'^[A-Z]')  # имена начинаются с заглавной буквы
    for line in lines:
        line = line.strip()
        if not line or line.startswith('Playing Time') or line.startswith('Player') or line.startswith('Opponent') or line.startswith('Squad Total'):
            continue
        # разделяем по табуляции или нескольким пробелам
        parts = re.split(r'\t+', line)
        if len(parts) < 9:
            parts = re.split(r' {2,}', line)
        if len(parts) < 9:
            continue
        try:
            name = parts[0].strip()
            pos = parts[1].strip().split(',')[0]  # основная позиция
            age_text = parts[2].strip()
            if '-' in age_text:
                age = int(age_text.split('-')[0])
            else:
                age = int(age_text) if age_text.isdigit() else 25
            mp = int(parts[3].strip()) if parts[3].strip().isdigit() else 0
            starts = int(parts[4].strip()) if parts[4].strip().isdigit() else 0
            minutes = int(parts[5].strip().replace(',', '')) if parts[5].strip().replace(',', '').isdigit() else 0
            # пропускаем 90s (индекс 6) и берём Gls (7), Ast (8)
            goals = int(parts[7].strip()) if len(parts) > 7 and parts[7].strip().isdigit() else 0
            assists = int(parts[8].strip()) if len(parts) > 8 and parts[8].strip().isdigit() else 0
        except (ValueError, IndexError):
            continue

        # фильтруем явно не игроков (могут попасть заголовки)
        if name in ('Player', 'Name'):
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

    if not players:
        print("❌ Не удалось извлечь игроков. Проверьте формат.")
        return 0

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
        """, (team_name, p['name'], pos, p['age'], p['appearances'], p['starts'],
              p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
              'clipboard', now))
        imported += 1

    conn.commit()
    conn.close()
    return imported

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python paste_team.py <Название команды>")
        print("Пример: python paste_team.py Mexico")
        sys.exit(1)
    team = sys.argv[1]
    count = parse_clipboard(team)
    if count:
        print(f"✅ Обновлено {count} игроков для {team}")
    else:
        print("❌ Ничего не добавлено.")