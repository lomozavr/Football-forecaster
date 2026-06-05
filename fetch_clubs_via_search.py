import requests
from bs4 import BeautifulSoup
import sqlite3
import os
import time
import urllib.parse

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

def search_player(player_name):
    """Ищет игрока на Transfermarkt и возвращает название клуба (или None)."""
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
        rows = table.find_all('tr', class_=['odd', 'even'])
        for row in rows:
            cells = row.find_all('td')
            if len(cells) < 4:
                continue
            # Проверяем, что вторая ячейка содержит имя (ссылку)
            name_cell = cells[1].find('a')
            if not name_cell:
                continue
            # Клуб в третьей ячейке
            club_cell = cells[2].find('a')
            if club_cell:
                return club_cell.text.strip()
        return None
    except Exception as e:
        print(f"  Ошибка поиска {player_name}: {e}")
        return None

def update_clubs():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # Проверяем, есть ли столбец club, и добавляем, только если его нет
    cur.execute("PRAGMA table_info(player_profiles)")
    columns = [col[1] for col in cur.fetchall()]
    if 'club' not in columns:
        cur.execute("ALTER TABLE player_profiles ADD COLUMN club TEXT DEFAULT ''")
        conn.commit()
        print("➕ Столбец 'club' добавлен.")
    else:
        print("ℹ️ Столбец 'club' уже существует.")

    # Получаем игроков, у которых клуб не указан
    cur.execute("SELECT team_name, player_name FROM player_profiles WHERE club IS NULL OR club = ''")
    players = cur.fetchall()
    total = len(players)
    print(f"🔍 Найдено {total} игроков без клуба. Начинаем поиск...")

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
        time.sleep(1.5)   # задержка, чтобы не получить бан

    conn.close()
    print("\n🎉 Клубы обновлены!")

if __name__ == "__main__":
    update_clubs()