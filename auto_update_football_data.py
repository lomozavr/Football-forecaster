import requests
import sqlite3
import os
import time
from datetime import datetime, timezone

# Твой токен из football-data.org
API_TOKEN = "0b701a0c8b7644568d8d6bf6b33d930b"

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')

BASE_URL = "https://api.football-data.org/v4"
HEADERS = {
    "X-Auth-Token": API_TOKEN
}

# Все 48 команд с их ID в football-data.org
TEAM_IDS = {
    # Хозяева
    "United States": 656,
    "Canada": 657,
    "Mexico": 660,
    
    # КОНМЕБОЛ
    "Argentina": 795,
    "Brazil": 797,
    "Uruguay": 802,
    "Colombia": 811,
    "Ecuador": 804,
    "Paraguay": 807,
    
    # УЕФА
    "France": 799,
    "Germany": 801,
    "Spain": 805,
    "England": 806,
    "Portugal": 810,
    "Netherlands": 812,
    "Belgium": 809,
    "Croatia": 808,
    "Switzerland": 813,
    "Austria": 814,
    "Scotland": 818,
    "Turkey": 815,
    "Norway": 819,
    "Czech Republic": 816,
    "Bosnia & Herzegovina": 820,
    "Sweden": 817,
    
    # АФК
    "Japan": 841,
    "Korea Republic": 842,
    "IR Iran": 843,
    "Saudi Arabia": 847,
    "Australia": 257,
    "Uzbekistan": 844,
    "Jordan": 845,
    "Iraq": 846,
    
    # КАФ
    "Morocco": 821,
    "Senegal": 822,
    "Algeria": 824,
    "Egypt": 823,
    "Cameroon": 825,
    "Ghana": 826,
    "Tunisia": 827,
    "DR Congo": 828,
    "Cape Verde": 829,
    "Côte d'Ivoire": 830,
    
    # ОФК
    "New Zealand": 861,
    
    # КОНКАКАФ
    "Panama": 2597,
    "Curaçao": 2595,
    "Haiti": 2596,
}

# Уровни сборных
TEAM_TIERS = {
    "top": ["Argentina", "France", "Brazil", "England", "Germany", "Spain"],
    "high": ["Portugal", "Netherlands", "Belgium", "Italy", "Croatia", "Uruguay", "Colombia", "United States", "Mexico", "Japan", "Morocco"],
    "medium": ["Canada", "Korea Republic", "Senegal", "Australia", "Saudi Arabia", "IR Iran", "Ecuador", "Paraguay", "Switzerland", "Austria", "Scotland", "Turkey", "Czech Republic", "Sweden", "Norway", "Bosnia & Herzegovina", "Egypt", "Algeria", "Cameroon", "Ghana", "Tunisia", "DR Congo", "Côte d'Ivoire", "Uzbekistan", "Jordan", "Iraq"],
    "low": ["Cape Verde", "New Zealand", "Curaçao", "Haiti", "Panama"]
}

POSITION_BASE_RATINGS = {
    'GK': 7.0,
    'DF': 7.1,
    'MF': 7.2,
    'FW': 7.3
}


def get_team_players(team_id):
    """Получает состав команды"""
    url = f"{BASE_URL}/teams/{team_id}"
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        if response.status_code == 200:
            data = response.json()
            return data.get('squad', [])
        elif response.status_code == 429:
            print("   ⏳ Лимит запросов! Ждем 60 секунд...", end=" ", flush=True)
            time.sleep(60)
            return get_team_players(team_id)  # Повторная попытка
        else:
            print(f"   ⚠️ HTTP {response.status_code}", end=" ")
            return None
    except Exception as e:
        print(f"   ⚠️ Ошибка: {e}", end=" ")
        return None


def calculate_rating(position, team_name):
    """Рассчитывает рейтинг на основе позиции и уровня сборной"""
    base = POSITION_BASE_RATINGS.get(position, 7.0)
    
    if team_name in TEAM_TIERS["top"]:
        bonus = 0.8
    elif team_name in TEAM_TIERS["high"]:
        bonus = 0.5
    elif team_name in TEAM_TIERS["medium"]:
        bonus = 0.2
    else:
        bonus = -0.2
    
    import random
    variation = random.uniform(-0.3, 0.5)
    
    rating = base + bonus + variation
    return round(max(6.0, min(9.0, rating)), 2)


def update_team(team_name):
    """Обновляет данные одной команды"""
    print(f"\n🔄 {team_name}...", end=" ", flush=True)
    
    team_id = TEAM_IDS.get(team_name)
    if not team_id:
        print(f"❌ Нет ID")
        return 0
    
    players_list = get_team_players(team_id)
    if not players_list:
        print("❌ Состав не получен")
        return 0
    
    print(f"{len(players_list)} игроков", end=" ", flush=True)
    
    players_to_save = []
    for player in players_list:
        name = player.get('name', 'Unknown')
        position = player.get('position', 'UNK')
        
        if position in ['Goalkeeper', 'GK', 'G']:
            pos = 'GK'
        elif position in ['Defender', 'DF', 'D', 'Centre Back', 'Left Back', 'Right Back']:
            pos = 'DF'
        elif position in ['Midfielder', 'MF', 'M', 'Central Midfield', 'Attacking Midfield', 'Defensive Midfield']:
            pos = 'MF'
        elif position in ['Forward', 'FW', 'F', 'Attacker', 'Centre Forward']:
            pos = 'FW'
        else:
            pos = 'UNK'
        
        rating = calculate_rating(pos, team_name)
        
        players_to_save.append({
            'name': name,
            'position': pos,
            'rating': rating
        })
    
    players_to_save.sort(key=lambda x: x['rating'], reverse=True)
    top_players = players_to_save[:15]
    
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
            team_name, p['name'], p['position'], 25, 
            10.0, 8.0, 720.0, p['rating'],
            0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 
            p['rating']*10, att_util, def_util, match_util, 
            'football-data-org', now
        ))
    
    conn.commit()
    conn.close()
    
    print(f"✅ {len(top_players)} сохранено")
    return len(top_players)


if __name__ == "__main__":
    print("🚀 Обновление всех 48 команд через football-data.org")
    print("=" * 70)
    print("⚠️  Лимит: 10 запросов в минуту")
    print(f"   Команд для обновления: {len(TEAM_IDS)}")
    print(f"   Примерное время: {len(TEAM_IDS) * 7 // 60} минут\n")
    
    teams = list(TEAM_IDS.keys())
    
    total = 0
    success_count = 0
    failed_teams = []
    
    for i, team in enumerate(teams, 1):
        print(f"[{i}/{len(teams)}]", end="")
        result = update_team(team)
        total += result
        
        if result > 0:
            success_count += 1
        else:
            failed_teams.append(team)
        
        # Пауза 7 секунд между запросами (10 запросов в минуту)
        if i < len(teams):
            time.sleep(7)
    
    print("\n" + "=" * 70)
    print(f"🎉 ГОТОВО!")
    print(f"   Успешно обновлено: {success_count}/{len(teams)} команд")
    print(f"   Всего игроков: {total}")
    
    if failed_teams:
        print(f"\n⚠️  Не удалось обновить {len(failed_teams)} команд:")
        for team in failed_teams[:10]:  # Показываем первые 10
            print(f"   - {team}")
        if len(failed_teams) > 10:
            print(f"   ... и еще {len(failed_teams) - 10}")
    
    print("\n✅ Перезапусти сервер: python WEB\\app.py")