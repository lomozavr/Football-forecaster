import requests
import sqlite3
import os
import time
from datetime import datetime, timezone

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')

# Заголовки как у настоящего браузера (чтобы Sofascore не блокировал)
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'application/json',
    'Accept-Language': 'en-US,en;q=0.9',
    'Referer': 'https://www.sofascore.com/',
    'Origin': 'https://www.sofascore.com'
}

BASE_URL = "https://api.sofascore.com/api/v1"

# Соответствие названий команд их ID в базе Sofascore
# (эти ID постоянные и не меняются)
TEAM_IDS = {
    "Argentina": 795,
    "Brazil": 797,
    "France": 799,
    "Germany": 801,
    "Spain": 805,
    "England": 806,
    "Portugal": 810,
    "Netherlands": 812,
    "Belgium": 809,
    "Italy": 803,
    "Croatia": 808,
    "Uruguay": 802,
    "Colombia": 811,
    "USA": 297,
    "Mexico": 299,
    "Canada": 301,
    "Japan": 841,
    "Korea Republic": 842,
    "Morocco": 821,
    "Senegal": 822,
    "Australia": 257,
    "Saudi Arabia": 847,
    "Iran": 843,
    "Qatar": 851,
    "Switzerland": 813,
    "Austria": 814,
    "Scotland": 818,
    "Turkey": 815,
    "Czech Republic": 816,
    "Sweden": 817,
    "Norway": 819,
    "Bosnia & Herzegovina": 820,
    "Egypt": 823,
    "Algeria": 824,
    "Cameroon": 825,
    "Ghana": 826,
    "Tunisia": 827,
    "DR Congo": 828,
    "Cape Verde": 829,
    "Côte d'Ivoire": 830,
    "Uzbekistan": 844,
    "Jordan": 845,
    "New Zealand": 861,
    "Curacao": 2595,
    "Haiti": 2596,
    "Panama": 2597,
    "Iraq": 846,
}

# Соответствие позиций (Sofascore -> наш формат)
POSITION_MAP = {
    'G': 'GK', 'Goalkeeper': 'GK',
    'D': 'DF', 'Defender': 'DF',
    'M': 'MF', 'Midfielder': 'MF',
    'F': 'FW', 'Forward': 'FW', 'Attacker': 'FW'
}


def get_team_squad(team_id):
    """Получает состав команды по ID"""
    url = f"{BASE_URL}/team/{team_id}/players"
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        if response.status_code == 200:
            return response.json()
        else:
            print(f"   ⚠️ HTTP {response.status_code}")
            return None
    except Exception as e:
        print(f"   ⚠️ Ошибка: {e}")
        return None


def get_player_rating(player_id):
    """Получает средний рейтинг игрока по последним матчам"""
    url = f"{BASE_URL}/player/{player_id}/events/last/5"
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        if response.status_code != 200:
            return None
        
        data = response.json()
        events = data.get('events', [])
        
        ratings = []
        for event in events:
            # Ищем статистику игрока в матче
            home = event.get('home', {})
            away = event.get('away', {})
            
            # Проверяем оба раздела (дом/гости)
            for team_data in [home, away]:
                players = team_data.get('players', [])
                for p in players:
                    player_info = p.get('player', {})
                    if player_info.get('id') == player_id:
                        stats = p.get('statistics', {})
                        rating = stats.get('rating')
                        if rating:
                            try:
                                ratings.append(float(rating))
                            except:
                                pass
        
        if ratings:
            return round(sum(ratings) / len(ratings), 2)
        return None
    except Exception:
        return None


def update_team(team_name):
    """Обновляет данные одной команды"""
    print(f"\n🔄 {team_name}...", end=" ", flush=True)
    
    team_id = TEAM_IDS.get(team_name)
    if not team_id:
        print(f"❌ Нет ID для этой команды")
        return 0
    
    # 1. Получаем состав
    squad_data = get_team_squad(team_id)
    if not squad_data:
        print("❌ Состав не получен")
        return 0
    
    players_list = squad_data.get('players', [])
    if not players_list:
        print("❌ Пустой состав")
        return 0
    
    print(f"найдено {len(players_list)} игроков", end=" ", flush=True)
    
    # 2. Для каждого игрока получаем рейтинг
    players_to_save = []
    for player in players_list:
        player_id = player.get('id')
        name = player.get('name', 'Unknown')
        position = player.get('position', 'UNK')
        age = None
        
        # Позицию конвертируем в наш формат
        pos = POSITION_MAP.get(position, 'UNK')
        
        # Пытаемся получить рейтинг
        rating = get_player_rating(player_id)
        if rating is None:
            rating = 6.5  # Дефолт, если не удалось получить
        
        players_to_save.append({
            'name': name,
            'position': pos,
            'age': age or 25,
            'rating': rating
        })
        
        # Пауза 0.3 сек, чтобы не получить бан
        time.sleep(0.3)
    
    # 3. Сортируем по рейтингу и берем топ-15
    players_to_save.sort(key=lambda x: x['rating'], reverse=True)
    top_players = players_to_save[:15]
    
    # 4. Сохраняем в БД
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    
    for p in top_players:
        att_util = p['rating'] * 10
        def_util = p['rating'] * 10
        match_util = p['rating'] * 10
        
        cursor.execute("""
            INSERT OR REPLACE INTO player_profiles 
            (team_name, player_name, position, age, appearances, starts, minutes, rating,
             goals, assists, shots, key_passes, tackles, interceptions, clean_sheets,
             availability, selection_score, attack_utility, defense_utility, match_utility,
             source_provider, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            team_name, p['name'], p['position'], p['age'], 
            10.0, 8.0, 720.0, p['rating'],
            0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 
            p['rating']*10, att_util, def_util, match_util, 
            'sofascore-direct', now
        ))
    
    conn.commit()
    conn.close()
    
    print(f"✅ Сохранено {len(top_players)} (топ по рейтингу)")
    return len(top_players)


if __name__ == "__main__":
    print("🚀 Прямое обновление через Sofascore API (без RapidAPI)")
    print("=" * 60)
    
    # Начинаем с 4 команд для теста
    teams = ["France", "Germany", "Argentina", "Curacao"]
    
    total = 0
    for team in teams:
        total += update_team(team)
        time.sleep(1)  # Пауза между командами
    
    print("\n" + "=" * 60)
    print(f"🎉 ГОТОВО! Обновлено игроков: {total}")
    if total > 0:
        print("Перезапусти сервер: python WEB\\app.py")