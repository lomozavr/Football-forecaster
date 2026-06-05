import subprocess, time, os, sys, sqlite3, random, socket
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime, timezone

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')

# ⚽ Все 48 команд с точными FBref ID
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

# ---------- Вспомогательные функции ----------
def is_port_open(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex(('127.0.0.1', port)) == 0

def launch_chrome(port=9222):
    """Запускает Chrome с удалённой отладкой в отдельном профиле."""
    if is_port_open(port):
        print(f"✅ Chrome уже слушает порт {port}")
        return

    # Ищем путь к Chrome
    chrome_candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Users\p\AppData\Local\Google\Chrome\Application\chrome.exe",
    ]
    chrome_exe = None
    for path in chrome_candidates:
        if os.path.exists(path):
            chrome_exe = path
            break
    if not chrome_exe:
        raise RuntimeError("Не удалось найти chrome.exe. Укажите путь вручную в переменной chrome_exe.")

    # Временная папка профиля
    user_data = os.path.join(os.environ['TEMP'], "chrome_debug_profile")
    os.makedirs(user_data, exist_ok=True)

    # Запускаем Chrome без --no-sandbox и других флагов, которые могут мешать
    cmd = [
        chrome_exe,
        f"--remote-debugging-port={port}",
        f"--user-data-dir={user_data}",
        "--new-window",
        "about:blank"
    ]
    print(f"Запуск Chrome: {' '.join(cmd)}")
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
    
    # Даём браузеру время на старт
    for i in range(30):
        if proc.poll() is not None:
            # Процесс завершился — читаем ошибку
            stderr = proc.stderr.read()
            print(f"❌ Chrome закрылся сам. Ошибка: {stderr}")
            raise RuntimeError("Chrome неожиданно завершился")
        if is_port_open(port):
            print(f"✅ Chrome запущен на порту {port}")
            return
        time.sleep(1)
    
    proc.kill()
    raise RuntimeError("Chrome не открыл порт за 30 секунд")
def get_driver():
    """Подключается к уже запущенному Chrome через порт отладки."""
    options = Options()
    options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    # Маскируем автоматизацию
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    return driver

def parse_table(driver, team_name, team_id):
    url = f"https://fbref.com/en/squads/{team_id}/{team_name}-Men-Stats"
    print(f"  Загрузка {url} ...")
    driver.get(url)
    try:
        WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.ID, "stats_standard"))
        )
    except:
        print(f"  ❌ Таблица не загрузилась")
        return []
    time.sleep(random.uniform(1, 3))
    rows = driver.find_elements(By.CSS_SELECTOR, "#stats_standard tbody tr:not(.thead)")
    players = []
    for row in rows:
        cells = row.find_elements(By.CSS_SELECTOR, "th, td")
        if len(cells) < 10:
            continue
        try:
            name = cells[0].text.strip()
            if not name or name == 'Player':
                continue
            pos = cells[1].text.strip().split(',')[0]
            age_text = cells[2].text.strip()
            age = int(age_text.split('-')[0]) if '-' in age_text else 25
            matches = int(cells[4].text or 0)
            starts = int(cells[5].text or 0)
            minutes = int(cells[6].text.replace(',', '') or 0)
            goals = int(cells[7].text or 0)
            assists = int(cells[8].text or 0)
            players.append({
                'name': name, 'position': pos, 'age': age,
                'matches': matches, 'starts': starts,
                'minutes': minutes, 'goals': goals, 'assists': assists
            })
        except:
            continue
    return players

def update_database():
    print("🚀 Автоматическое обновление базы (ручной Chrome)\n")
    launch_chrome(9222)          # Запускает Chrome, не трогая ваши окна
    driver = get_driver()        # Подключается к нему
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    now = datetime.now(timezone.utc).isoformat()
    total = 0

    for team_id, team_name in TEAMS_TO_UPDATE.items():
        print(f"\n📊 {team_name}")
        players = parse_table(driver, team_name, team_id)
        if not players:
            print("  ⏭️  Пропущено")
            continue
        for p in players:
            pos_raw = p['position'].upper()
            if 'GK' in pos_raw: pos = 'GK'
            elif any(x in pos_raw for x in ['DF','CB','LB','RB','WB']): pos = 'DF'
            elif any(x in pos_raw for x in ['MF','CM','DM','AM']): pos = 'MF'
            else: pos = 'FW'
            rating = 6.5 + p['goals']*0.3 + p['assists']*0.2 + min(p['minutes']/1000,2)*0.1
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
            """, (team_name, p['name'], pos, p['age'], p['matches'], p['starts'],
                  p['minutes'], rating, p['goals'], p['assists'], att, def_, match,
                  'fbref-auto-chrome', now))
        conn.commit()
        print(f"  ✅ {len(players)} игроков")
        total += len(players)
        time.sleep(2)

    # Пересчёт силы команд
    print("\n🔄 Обновление командных рейтингов...")
    cur.execute("DELETE FROM team_profiles")
    cur.execute("""
        SELECT team_name, attack_utility, defense_utility, match_utility
        FROM player_profiles WHERE source_provider='fbref-auto-chrome'
    """)
    d = {}
    for t, a, df, m in cur.fetchall():
        d.setdefault(t, {'att':[], 'def':[], 'form':[]})
        d[t]['att'].append(a); d[t]['def'].append(df); d[t]['form'].append(m)
    for team, v in d.items():
        att = sum(sorted(v['att'], reverse=True)[:11])/min(11, len(v['att']))
        de = sum(sorted(v['def'], reverse=True)[:11])/min(11, len(v['def']))
        fo = sum(sorted(v['form'], reverse=True)[:11])/min(11, len(v['form']))
        cur.execute("""
            INSERT INTO team_profiles (team_name, source_provider, attack_strength, defense_strength, form_strength, updated_at)
            VALUES (?,?,?,?,?,?)
        """, (team, 'fbref-auto-chrome', att, de, fo, now))
    conn.commit()
    conn.close()
    driver.quit()
    print(f"\n🎉 ГОТОВО! Обновлено {total} игроков.")

if __name__ == "__main__":
    update_database()