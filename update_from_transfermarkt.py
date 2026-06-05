import requests
from bs4 import BeautifulSoup
import sqlite3
import os
import time
from datetime import datetime, timezone

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')

# Вставьте сюда ID всех 48 сборных (я оставил только 10 для примера)
TRANSFERMARKT_IDS = {
    "Argentina": 3433,
    "France": 3377,
    "Brazil": 3439,
    "England": 3299,
    "Germany": 3262,
    "Spain": 3375,
    "Portugal": 3300,
    "Netherlands": 3379,
    "Belgium": 3382,
    "Croatia": 3556,
    # Добавьте остальные по шаблону "Название": ID,
}

def get_headers():
    return {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml',
    }

def fetch_squad(team_name, team_id):
    url = f"https://www.transfermarkt.com/{team_name.lower()}/kader/verein/{team_id}"
    print(f"  Загрузка {url} ...")
    resp = requests.get(url, headers=get_headers(), timeout=15)
    if resp.status_code != 200:
        print(f"  ❌ HTTP {resp.status_code}")
        return []
    soup = BeautifulSoup(resp.content, 'html.parser')
    # Таблица состава
    table = soup.find('table', class_='items')
    if not table:
        print("  ❌ Таблица не найдена")
        return []
    players = []
    rows = table.find_all('tr', class_=['odd', 'even'])
    for row in rows:
        cells = row.find_all('td')
        if len(cells) < 6:
            continue
        # Имя
        name_cell = cells[1].find('a')
        if not name_cell:
            continue
        name = name_cell.text.strip()
        # Позиция (обычно 5-я колонка)
        pos = cells[4].text.strip()
        # Возраст (6-я колонка)
        age_text = cells[5].text.strip()
        age = int(age_text) if age_text.isdigit() else 25
        players.append({'name': name, 'position': pos, 'age': age})
    return players

def update_database():
    print("🚀 Обновление составов через Transfermarkt\n")
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    total = 0

    for team_name, team_id in TRANSFERMARKT_IDS.items():
        print(f"📊 {team_name}")
        players = fetch_squad(team_name, team_id)
        if not players:
            print("  ⏭️  Пропущено")
            continue

        for p in players:
            # Нормализация позиции (Transfermarkt использует 'Goalkeeper', 'Centre-Back' и т.д.)
            raw = p['position'].lower()
            if 'keeper' in raw or 'goalkeeper' in raw:
                pos = 'GK'
            elif 'back' in raw or 'defender' in raw:
                pos = 'DF'
            elif 'midfield' in raw or 'midfielder' in raw:
                pos = 'MF'
            else:
                pos = 'FW'

            # Обновляем возраст и позицию, рейтинг оставляем прежний (или 6.5 по умолчанию)
            cursor.execute("""
                INSERT INTO player_profiles (team_name, player_name, position, age, rating, source_provider, updated_at)
                VALUES (?, ?, ?, ?, 6.5, 'transfermarkt', ?)
                ON CONFLICT(team_name, player_name) DO UPDATE SET
                    position = excluded.position,
                    age = excluded.age,
                    updated_at = excluded.updated_at
            """, (team_name, p['name'], pos, p['age'], now))

        conn.commit()
        print(f"  ✅ {len(players)} игроков")
        total += len(players)
        time.sleep(2)   # вежливая пауза

    conn.close()
    print(f"\n🎉 Готово! Обновлено {total} записей.")

if __name__ == "__main__":
    update_database()