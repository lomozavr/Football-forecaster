import requests
from bs4 import BeautifulSoup
import sqlite3
import os
import time
import random

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

# ID команд на FBref
TEAMS = {
    "Argentina": "9cee3c26",
    "France": "39b40f87",
    "Brazil": "7f62c1cd",
    "England": "b1c1b48e",
    "Germany": "c6b1b48e",
    "Spain": "c8b1b48e",
    "Portugal": "d0b1b48e",
    "Netherlands": "d2b1b48e",
    "Belgium": "d4b1b48e",
    "Croatia": "d6b1b48e",
}

def create_session():
    """Создает сессию с правильными заголовками для обхода блокировки"""
    session = requests.Session()
    
    # Маскируемся под обычный браузер
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Accept-Encoding': 'gzip, deflate, br',
        'DNT': '1',
        'Connection': 'keep-alive',
        'Upgrade-Insecure-Requests': '1',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'none',
        'Sec-Fetch-User': '?1',
        'Cache-Control': 'max-age=0',
    })
    
    return session

def parse_team(session, team_name, team_id):
    """Парсинг состава команды с FBref"""
    url = f"https://fbref.com/en/squads/{team_id}/{team_name}-Stats"
    
    try:
        print(f"  Загрузка {team_name}...")
        
        # Сначала заходим на главную для получения кук
        session.get("https://fbref.com/en/", timeout=10)
        time.sleep(2)
        
        # Затем загружаем страницу команды
        response = session.get(url, timeout=15)
        
        if response.status_code == 429:
            print(f"  ⚠️ Rate limit, ждем 60 секунд...")
            time.sleep(60)
            response = session.get(url, timeout=15)
        
        if response.status_code != 200:
            print(f"  ❌ HTTP {response.status_code}")
            return []
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Ищем таблицу со статистикой
        table = soup.find('table', id='stats_standard')
        if not table:
            print(f"  ❌ Таблица не найдена")
            # Попробуем найти любую таблицу с игроками
            all_tables = soup.find_all('table')
            print(f"  Найдено таблиц: {len(all_tables)}")
            for i, t in enumerate(all_tables):
                print(f"    Таблица {i}: id={t.get('id')}, class={t.get('class')}")
            return []
        
        players = []
        tbody = table.find('tbody')
        if not tbody:
            return []
        
        rows = tbody.find_all('tr')
        
        for row in rows:
            if row.get('class') and 'thead' in row.get('class', []):
                continue
            
            cells = row.find_all(['th', 'td'])
            if len(cells) < 8:
                continue
            
            try:
                name = cells[0].get_text(strip=True)
                if not name or name == 'Player':
                    continue
                
                position = cells[1].get_text(strip=True) if len(cells) > 1 else 'MF'
                age_text = cells[2].get_text(strip=True) if len(cells) > 2 else '25-000'
                
                # Парсим возраст (может быть "25-123" или просто "25")
                if '-' in age_text:
                    age = int(age_text.split('-')[0])
                else:
                    age = int(age_text) if age_text.isdigit() else 25
                
                # Статистика
                matches = int(cells[4].get_text(strip=True)) if len(cells) > 4 and cells[4].get_text(strip=True).isdigit() else 0
                minutes_text = cells[6].get_text(strip=True).replace(',', '') if len(cells) > 6 else '0'
                minutes = int(minutes_text) if minutes_text.isdigit() else 0
                goals = int(cells[7].get_text(strip=True)) if len(cells) > 7 and cells[7].get_text(strip=True).isdigit() else 0
                assists = int(cells[8].get_text(strip=True)) if len(cells) > 8 and cells[8].get_text(strip=True).isdigit() else 0
                
                players.append({
                    'name': name,
                    'position': position,
                    'age': age,
                    'matches': matches,
                    'minutes': minutes,
                    'goals': goals,
                    'assists': assists
                })
                
            except Exception as e:
                continue
        
        return players
        
    except Exception as e:
        print(f"  ❌ Ошибка: {e}")
        return []

def main():
    print("🚀 Парсинг FBref с обходом блокировки\n")
    
    # Создаем базу данных
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS player_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            team_name TEXT,
            player_name TEXT,
            position TEXT,
            age INTEGER,
            appearances INTEGER,
            minutes INTEGER,
            goals INTEGER,
            assists INTEGER,
            rating REAL,
            attack_utility REAL,
            defense_utility REAL,
            match_utility REAL,
            source_provider TEXT DEFAULT 'fbref-direct'
        )
    """)
    
    session = create_session()
    total = 0
    
    for team_name, team_id in TEAMS.items():
        print(f"\n📊 {team_name}:")
        
        players = parse_team(session, team_name, team_id)
        
        if not players:
            print(f"  ⏭️ Пропускаем (нет данных)")
            continue
        
        for p in players:
            # Нормализация позиции
            pos = p['position'].upper()
            if 'GK' in pos:
                pos = 'GK'
            elif any(x in pos for x in ['DF', 'CB', 'LB', 'RB', 'WB']):
                pos = 'DF'
            elif any(x in pos for x in ['MF', 'CM', 'DM', 'AM', 'LM', 'RM']):
                pos = 'MF'
            else:
                pos = 'FW'
            
            # Расчет рейтинга
            rating = 6.5 + p['goals'] * 0.3 + p['assists'] * 0.2 + min(p['minutes']/1000, 2) * 0.1
            rating = round(max(6.0, min(9.5, rating)), 2)
            
            att_util = rating * 10 + p['goals'] * 2 + p['assists']
            def_util = rating * 10
            match_util = (att_util + def_util) / 2
            
            cursor.execute("""
                INSERT OR REPLACE INTO player_profiles 
                (team_name, player_name, position, age, appearances, minutes,
                 goals, assists, rating, attack_utility, defense_utility, match_utility)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (team_name, p['name'], pos, p['age'], p['matches'],
                  p['minutes'], p['goals'], p['assists'], rating,
                  att_util, def_util, match_util))
            
            total += 1
        
        # Случайная задержка 3-7 секунд
        delay = random.uniform(3, 7)
        print(f"  ⏳ Ожидание {delay:.1f} сек...")
        time.sleep(delay)
    
    conn.commit()
    conn.close()
    
    print(f"\n✅ Готово! Добавлено {total} игроков в {DB_PATH}")

if __name__ == "__main__":
    main()