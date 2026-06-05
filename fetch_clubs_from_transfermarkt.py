import requests
from bs4 import BeautifulSoup
import sqlite3
import os
import time

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')

# ID команд на Transfermarkt (ваш проверенный список)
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
    "Switzerland": 3384,
    "Austria": 3385,
    "Turkey": 3386,
    "Scotland": 3387,
    "Czech Republic": 3388,
    "Norway": 3389,
    "Bosnia and Herzegovina": 3390,
    "Serbia": 3391,
    "Sweden": 3392,
    "Morocco": 3393,
    "Senegal": 3394,
    "Egypt": 3395,
    "Algeria": 3396,
    "Ghana": 3397,
    "South Africa": 3398,
    "Tunisia": 3399,
    "Cape Verde": 3400,
    "DR Congo": 3401,
    "Ivory Coast": 3402,
    "Japan": 3403,
    "South Korea": 3404,
    "Iran": 3405,
    "Saudi Arabia": 3406,
    "Australia": 3407,
    "Qatar": 3408,
    "Iraq": 3409,
    "Jordan": 3410,
    "Uzbekistan": 3411,
    "USA": 3412,
    "Canada": 3413,
    "Mexico": 3414,
    "Uruguay": 3415,
    "Colombia": 3416,
    "Ecuador": 3417,
    "Paraguay": 3418,
    "Haiti": 3419,
    "Curacao": 3420,
    "Panama": 3421,
    "New Zealand": 3422,
}

def fetch_club_for_player(team_id, player_name):
    """Ищет клуб игрока на странице состава Transfermarkt."""
    url = f"https://www.transfermarkt.com/verein/startseite/verein/{team_id}"
    headers = {'User-Agent': 'Mozilla/5.0'}
    resp = requests.get(url, headers=headers)
    if resp.status_code != 200:
        return None
    soup = BeautifulSoup(resp.content, 'html.parser')
    # Ищем таблицу состава
    table = soup.find('table', class_='items')
    if not table:
        return None
    for row in table.find_all('tr', class_=['odd', 'even']):
        cells = row.find_all('td')
        if len(cells) < 6:
            continue
        name_cell = cells[1].find('a')
        if not name_cell:
            continue
        name = name_cell.text.strip()
        if name.lower() == player_name.lower():
            club_cell = cells[2].find('a')
            if club_cell:
                return club_cell.text.strip()
    return None

def update_clubs():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("ALTER TABLE player_profiles ADD COLUMN club TEXT DEFAULT ''")
    cur.execute("ALTER TABLE player_profiles ADD COLUMN league_strength REAL DEFAULT 0.7")
    conn.commit()

    for team, tm_id in TRANSFERMARKT_IDS.items():
        print(f"Обрабатываю {team}...")
        cur.execute("SELECT player_name FROM player_profiles WHERE team_name = ?", (team,))
        players = [row[0] for row in cur.fetchall()]
        for player in players:
            club = fetch_club_for_player(tm_id, player)
            if club:
                cur.execute("UPDATE player_profiles SET club = ? WHERE team_name = ? AND player_name = ?",
                            (club, team, player))
        conn.commit()
        time.sleep(2)   # вежливая пауза
    conn.close()
    print("Клубы собраны.")

if __name__ == "__main__":
    update_clubs()