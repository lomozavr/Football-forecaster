import cloudscraper
from bs4 import BeautifulSoup
import sqlite3
import os
import time
from datetime import datetime, timezone

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')

# Все команды, которые вы прислали (точные FBref ID)
TEAMS_TO_UPDATE = {
    "f9fddd6e": "Argentina",
    "b1b36dcd": "France",
    "304635c3": "Brazil",
    "1862c019": "England",
    "c1e40422": "Germany",
    "b561dd30": "Spain",
    "4a1b4ea8": "Portugal",
    "5bb5024a": "Netherlands",
    "361422b9": "Belgium",
    "7b08e376": "Croatia",
    "81021a70": "Switzerland",
    "d5121f10": "Austria",
    "ac6bcf92": "Turkey",
    "602d3994": "Scotland",
    "2740937c": "Czech Republic",
    "599eba19": "Norway",
    "6c5ef1c3": "Bosnia and Herzegovina",
    "1d6f5c9b": "Serbia",
    "296f69e7": "Sweden",
    "af41ccda": "Morocco",
    "9ab5c684": "Senegal",
    "b8889750": "Egypt",
    "1e2dba57": "Algeria",
    "9349828d": "Ghana",
    "506f1741": "South Africa",
    "a7c7562a": "Tunisia",
    "31fa6fa6": "Cape Verde",
    "9be9f315": "DR Congo",
    "24772b12": "Ivory Coast",
    "ffcf1690": "Japan",
    "473f0fbf": "South Korea",
    "6a08f71e": "Iran",
    "6e84edac": "Saudi Arabia",
    "b90bf4f9": "Australia",
    "9b696ed1": "Qatar",
    "ec843efd": "Iraq",
    "3e22f0fa": "Jordan",
    "cd389e75": "Uzbekistan",
    "0f66725b": "USA",
    "9c6d90a0": "Canada",
    "b009a548": "Mexico",
    "870e020f": "Uruguay",
    "ab73cfe5": "Colombia",
    "123acaf8": "Ecuador",
    "d2043442": "Paraguay",
    "61828292": "Haiti",
    "e0f5893a": "Curacao",
    "6061a82d": "Panama",
    "259855f0": "New Zealand",
}

def create_scraper():
    scraper = cloudscraper.create_scraper(
        browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False}
    )
    return scraper

def parse_team_page(scraper, team_name, team_id):
    url = f"https://fbref.com/en/squads/{team_id}/{team_name}-Stats"
    print(f"  Загрузка {url} ...")
    try:
        response = scraper.get(url, timeout=30)
        if response.status_code == 403:
            print(f"  ❌ Доступ запрещён (403)")
            return []
        if response.status_code != 200:
            print(f"  ❌ HTTP {response.status_code}")
            return []

        soup = BeautifulSoup(response.content, 'html.parser')
        table = soup.find('table', {'id': 'stats_standard'})
        if not table:
            print(f"  ❌ Таблица stats_standard не найдена")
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
            if len(cells) < 10:
                continue
            try:
                name = cells[0].get_text(strip=True)
                if not name or name == 'Player':
                    continue
                position = cells[1].get_text(strip=True)
                age_text = cells[2].get_text(strip=True)
                matches = cells[4].get_text(strip=True)
                starts = cells[5].get_text(strip=True)
                minutes = cells[6].get_text(strip=True).replace(',', '')
                goals = cells[7].get_text(strip=True)
                assists = cells[8].get_text(strip=True)

                if '-' in age_text:
                    age = int(age_text.split('-')[0])
                else:
                    age = int(age_text) if age_text.isdigit() else 25

                def safe_int(val):
                    try:
                        return int(val)
                    except:
                        return 0

                players.append({
                    'name': name,
                    'position': position.split(',')[0].strip(),
                    'age': age,
                    'appearances': safe_int(matches),
                    'starts': safe_int(starts),
                    'minutes': safe_int(minutes),
                    'goals': safe_int(goals),
                    'assists': safe_int(assists)
                })
            except:
                continue
        return players
    except Exception as e:
        print(f"  ❌ Ошибка: {e}")
        return []

def update_database():
    print("🚀 Запуск обновления через cloudscraper + FBref\n")
    scraper = create_scraper()
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    total_updated = 0

    for team_id, team_name in TEAMS_TO_UPDATE.items():
        print(f"\n📊 {team_name} (ID: {team_id})")
        players = parse_team_page(scraper, team_name, team_id)
        if not players:
            print("  ⏭️  Пропущено (нет данных)")
            continue

        for p in players:
            pos_raw = p['position'].upper()
            if 'GK' in pos_raw:
                pos = 'GK'
            elif any(x in pos_raw for x in ['DF', 'CB', 'LB', 'RB', 'WB']):
                pos = 'DF'
            elif any(x in pos_raw for x in ['MF', 'CM', 'DM', 'AM']):
                pos = 'MF'
            else:
                pos = 'FW'

            rating = 6.5 + p['goals'] * 0.3 + p['assists'] * 0.2 + min(p['minutes'] / 1000, 2) * 0.1
            rating = round(max(6.0, min(9.5, rating)), 2)

            att_util = rating * 10 + p['goals'] * 2 + p['assists']
            def_util = rating * 10
            match_util = (att_util + def_util) / 2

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
                'fbref-cloudscraper', now
            ))

        conn.commit()
        print(f"  ✅ Обновлено/добавлено {len(players)} игроков")
        total_updated += len(players)
        time.sleep(5)

    print("\n🔄 Пересчёт силы команд...")
    cursor.execute("DELETE FROM team_profiles")
    cursor.execute("""
        SELECT team_name, attack_utility, defense_utility, match_utility
        FROM player_profiles WHERE source_provider = 'fbref-cloudscraper'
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
        sorted_att = sorted(utils['att'], reverse=True)[:11]
        sorted_def = sorted(utils['def'], reverse=True)[:11]
        sorted_form = sorted(utils['form'], reverse=True)[:11]
        att_avg = sum(sorted_att) / len(sorted_att) if sorted_att else 50
        def_avg = sum(sorted_def) / len(sorted_def) if sorted_def else 50
        form_avg = sum(sorted_form) / len(sorted_form) if sorted_form else 50

        cursor.execute("""
            INSERT INTO team_profiles (team_name, source_provider, attack_strength, defense_strength, form_strength, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (team, 'fbref-cloudscraper', att_avg, def_avg, form_avg, now))

    conn.commit()
    conn.close()
    print(f"\n🎉 ГОТОВО! Всего обновлено записей: {total_updated}")
    print("Теперь можно перезапустить веб-приложение.")

if __name__ == "__main__":
    update_database()