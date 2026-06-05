"""
Автообновление player_profiles через Selenium + fbref.com.
Запускать: python update_from_fbref_selenium.py
Требуется: pip install selenium webdriver-manager
"""

import sqlite3
import os
import time
import random
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime, timezone

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')

# Словарь команд, которые нужно обновить (FBref ID : ваше название команды)
# FBref ID можно посмотреть в URL страницы состава, например:
# https://fbref.com/en/squads/9cee3c26/Argentina-Stats  -> ID = 9cee3c26
TEAMS_TO_UPDATE = {
    # Хозяева
    "f1b1b48e": "USA",
    "f3b1b48e": "Canada",
    "b009a548": "Mexico",
    # Южная Америка
    "9cee3c26": "Argentina",
    "7f62c1cd": "Brazil",
    "9c1b1b48e": "Uruguay",
    "8b1b1b48e": "Colombia",
    "7c1b1b48e": "Ecuador",
    "8c1b1b48e": "Paraguay",
    # Европа
    "39b40f87": "France",
    "b1c1b48e": "England",
    "c8b1b48e": "Spain",
    "c6b1b48e": "Germany",
    "d0b1b48e": "Portugal",
    "d2b1b48e": "Netherlands",
    "d4b1b48e": "Belgium",
    "d6b1b48e": "Croatia",
    "d8b1b48e": "Switzerland",
    "e0b1b48e": "Denmark",
    "e2b1b48e": "Austria",
    "e4b1b48e": "Turkey",
    "e6b1b48e": "Scotland",
    "e8b1b48e": "Czech Republic",
    "f0b1b48e": "Norway",
    "f4b1b48e": "Bosnia and Herzegovina",
    # Африка
    "h1b1b48e": "Morocco",
    "h2b1b48e": "Senegal",
    "h3b1b48e": "Egypt",
    "h4b1b48e": "Algeria",
    "h5b1b48e": "Ghana",
    "h6b1b48e": "South Africa",
    "h7b1b48e": "Tunisia",
    "h8b1b48e": "Cape Verde",
    "i1b1b48e": "DR Congo",
    # Азия
    "g1b1b48e": "Japan",
    "g2b1b48e": "South Korea",
    "g3b1b48e": "Iran",
    "g4b1b48e": "Saudi Arabia",
    "g5b1b48e": "Australia",
    "g6b1b48e": "Qatar",
    "g7b1b48e": "Iraq",
    "g8b1b48e": "Jordan",
    # Северная Америка
    "j1b1b48e": "Costa Rica",
    "j2b1b48e": "Panama",
    "j3b1b48e": "Curacao",
    "j4b1b48e": "Haiti",
    # Океания
    "k1b1b48e": "New Zealand",
}

def create_driver():
    options = webdriver.ChromeOptions()
    # Необходимые опции для стабильной работы на Windows
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--remote-debugging-port=0')
    # Скрываем автоматизацию
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    # User-Agent
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
    prefs = {"profile.default_content_setting_values.notifications": 2}
    options.add_experimental_option("prefs", prefs)
    
    # Путь к chromedriver – webdriver-manager сам скачает, но можно указать принудительно
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver

def parse_fbref_table(driver, team_name, team_id):
    """Парсит таблицу stats_standard на странице состава команды."""
    url = f"https://fbref.com/en/squads/{team_id}/{team_name}-Stats"
    print(f"  Загрузка {url} ...")
    driver.get(url)

    # Ждём появления таблицы (до 15 секунд)
    try:
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "stats_standard"))
        )
    except:
        print(f"  ❌ Таблица не загрузилась для {team_name}")
        return []

    # Дополнительная пауза для полной подгрузки данных
    time.sleep(random.uniform(2, 4))

    players_data = []
    # Ищем все строки таблицы, исключая заголовочные
    rows = driver.find_elements(By.CSS_SELECTOR, "#stats_standard tbody tr:not(.thead)")
    print(f"  Найдено строк: {len(rows)}")

    for row in rows:
        try:
            # Извлекаем ячейки
            cells = row.find_elements(By.CSS_SELECTOR, "th, td")
            if len(cells) < 10:
                continue

            # Парсим основные поля
            name = cells[0].text.strip()
            if not name or name == 'Player':
                continue

            position = cells[1].text.strip()          # например "FW,MF"
            age_text = cells[2].text.strip()          # "28-123" или просто "28"
            matches = cells[4].text.strip()           # матчи
            starts = cells[5].text.strip()            # в старте
            minutes = cells[6].text.strip().replace(',', '')  # минуты
            goals = cells[7].text.strip()             # голы
            assists = cells[8].text.strip()           # голевые
            # Дополнительно можно собрать: shots (9), shots_on_target (10) и т.д.

            # Преобразование возраста
            if '-' in age_text:
                age = int(age_text.split('-')[0])
            else:
                age = int(age_text) if age_text.isdigit() else 25

            # Преобразование числовых значений, замена пустых строк на 0
            def safe_int(val):
                try:
                    return int(val)
                except:
                    return 0

            players_data.append({
                'name': name,
                'position': position.split(',')[0].strip(),  # основная позиция
                'age': age,
                'appearances': safe_int(matches),
                'starts': safe_int(starts),
                'minutes': safe_int(minutes),
                'goals': safe_int(goals),
                'assists': safe_int(assists),
            })
        except Exception as e:
            continue

    return players_data

def update_database():
    """Основная функция обновления."""
    print("🚀 Запуск обновления через Selenium + FBref\n")
    driver = create_driver()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    total_updated = 0

    try:
        for team_id, team_name in TEAMS_TO_UPDATE.items():
            print(f"📊 {team_name} (ID: {team_id})")
            players = parse_fbref_table(driver, team_name, team_id)
            if not players:
                print("  ⏭️  Пропущено (нет данных)")
                continue

            for p in players:
                # Нормализация позиции
                pos_raw = p['position'].upper()
                if 'GK' in pos_raw:
                    pos = 'GK'
                elif any(x in pos_raw for x in ['DF', 'CB', 'LB', 'RB', 'WB']):
                    pos = 'DF'
                elif any(x in pos_raw for x in ['MF', 'CM', 'DM', 'AM']):
                    pos = 'MF'
                else:
                    pos = 'FW'

                # Расчет рейтинга (базовый + бонусы)
                rating = 6.5
                rating += p['goals'] * 0.3
                rating += p['assists'] * 0.2
                rating += min(p['minutes'] / 1000, 2) * 0.1   # игровое время
                rating = round(max(6.0, min(9.5, rating)), 2)

                # Утилити (как в вашей изначальной модели)
                att_util = rating * 10 + p['goals'] * 2 + p['assists']
                def_util = rating * 10
                match_util = (att_util + def_util) / 2

                # Обновление или вставка записи (по team_name + player_name)
                cursor.execute("""
                    INSERT INTO player_profiles 
                        (team_name, player_name, position, age, appearances, starts, minutes,
                         rating, goals, assists, attack_utility, defense_utility, match_utility,
                         source_provider, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(team_name, player_name) DO UPDATE SET
                        position = excluded.position,
                        age = excluded.age,
                        appearances = excluded.appearances,
                        starts = excluded.starts,
                        minutes = excluded.minutes,
                        rating = excluded.rating,
                        goals = excluded.goals,
                        assists = excluded.assists,
                        attack_utility = excluded.attack_utility,
                        defense_utility = excluded.defense_utility,
                        match_utility = excluded.match_utility,
                        source_provider = excluded.source_provider,
                        updated_at = excluded.updated_at
                """, (
                    team_name, p['name'], pos, p['age'],
                    p['appearances'], p['starts'], p['minutes'],
                    rating, p['goals'], p['assists'],
                    att_util, def_util, match_util,
                    'fbref-selenium', now
                ))

            conn.commit()
            print(f"  ✅ Обновлено/добавлено {len(players)} игроков")
            total_updated += len(players)

            # Случайная задержка между командами (5–10 сек)
            delay = random.uniform(5, 10)
            print(f"  ⏳ Ожидание {delay:.1f} сек...")
            time.sleep(delay)

        # Пересчёт силы команд
        print("\n🔄 Пересчёт силы команд...")
        cursor.execute("DELETE FROM team_profiles")

        # Собираем utility по всем командам
        cursor.execute("""
            SELECT team_name, attack_utility, defense_utility, match_utility
            FROM player_profiles
            WHERE source_provider = 'fbref-selenium'
        """)
        team_utils = {}
        for row in cursor.fetchall():
            team, att, def_, form = row
            if team not in team_utils:
                team_utils[team] = {'att': [], 'def': [], 'form': []}
            team_utils[team]['att'].append(att)
            team_utils[team]['def'].append(def_)
            team_utils[team]['form'].append(form)

        for team, utils in team_utils.items():
            # Берём топ-11 игроков по каждой utility
            sorted_att = sorted(utils['att'], reverse=True)[:11]
            sorted_def = sorted(utils['def'], reverse=True)[:11]
            sorted_form = sorted(utils['form'], reverse=True)[:11]

            att_avg = sum(sorted_att) / len(sorted_att) if sorted_att else 50
            def_avg = sum(sorted_def) / len(sorted_def) if sorted_def else 50
            form_avg = sum(sorted_form) / len(sorted_form) if sorted_form else 50

            cursor.execute("""
                INSERT INTO team_profiles (team_name, source_provider, attack_strength, defense_strength, form_strength, updated_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (team, 'fbref-selenium', att_avg, def_avg, form_avg, now))

        conn.commit()

    except Exception as e:
        print(f"\n❌ Критическая ошибка: {e}")
    finally:
        driver.quit()
        conn.close()

    print(f"\n🎉 ГОТОВО! Всего обновлено записей: {total_updated}")
    print("Теперь можно перезапустить веб-приложение.")

if __name__ == "__main__":
    update_database()