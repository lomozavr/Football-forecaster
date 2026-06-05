import sqlite3
import os
import requests
from bs4 import BeautifulSoup
import time
import urllib.parse

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

def clean_database():
    """Удаляет дубликаты и игроков без минут."""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Удаляем дубликаты (оставляем запись с максимальным id)
    cur.execute("""
        DELETE FROM player_profiles
        WHERE id NOT IN (
            SELECT MAX(id)
            FROM player_profiles
            GROUP BY team_name, player_name
        )
    """)

    # Удаляем игроков, у которых нет минут (не играли)
    cur.execute("DELETE FROM player_profiles WHERE minutes = 0 OR minutes IS NULL")

    conn.commit()
    conn.close()
    print("✅ База очищена от дубликатов и неигравших футболистов.")

def search_player(player_name):
    """Ищет игрока на Transfermarkt и возвращает название клуба."""
    query = urllib.parse.quote(player_name)
    url = f"https://www.transfermarkt.com/schnellsuche/ergebnis/schnellsuche?query={query}"
    try:
        resp = requests.get(url, headers=HEADERS, timeout=10)
        if resp.status_code != 200:
            return None
        soup = BeautifulSoup(resp.content, 'html.parser')
        table = soup.find('table', class_='items')
        if not table:
            return None
        for row in table.find_all('tr', class_=['odd', 'even']):
            cells = row.find_all('td')
            if len(cells) < 4:
                continue
            # Проверяем, что вторая ячейка содержит имя игрока (ссылку)
            name_cell = cells[1].find('a')
            if not name_cell:
                continue
            # Ищем клуб в третьей ячейке
            club_cell = cells[2].find('a')
            if club_cell:
                return club_cell.text.strip()
        return None
    except Exception as e:
        print(f"  Ошибка поиска {player_name}: {e}")
        return None

def fetch_clubs():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Добавляем столбец club, если его нет
    cur.execute("PRAGMA table_info(player_profiles)")
    columns = [col[1] for col in cur.fetchall()]
    if 'club' not in columns:
        cur.execute("ALTER TABLE player_profiles ADD COLUMN club TEXT DEFAULT ''")
        conn.commit()

    # Ищем игроков без клуба (среди тех, у кого есть минуты)
    cur.execute("SELECT team_name, player_name FROM player_profiles WHERE club IS NULL OR club = ''")
    players = cur.fetchall()
    total = len(players)
    print(f"🔍 Осталось {total} игроков без клуба. Начинаем поиск...")

    for idx, (team, name) in enumerate(players, 1):
        print(f"{idx}/{total}: {name} ({team})...", end=' ', flush=True)
        club = search_player(name)
        if club:
            cur.execute("UPDATE player_profiles SET club = ? WHERE team_name = ? AND player_name = ?",
                        (club, team, name))
            conn.commit()
            print(f"✅ {club}")
        else:
            print("❌ не найден")
        time.sleep(1.5)

    conn.close()
    print("\n🎉 Клубы обновлены!")

if __name__ == "__main__":
    clean_database()
    fetch_clubs()