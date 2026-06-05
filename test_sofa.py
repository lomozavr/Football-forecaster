import requests
import os

# Отключаем использование системных прокси
session = requests.Session()
session.trust_env = False  # КЛЮЧЕВАЯ СТРОКА!

url = "https://api.sofascore.com/api/v1/team/795/players"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'application/json',
    'Referer': 'https://www.sofascore.com/'
}

print("Тестируем прямой Sofascore API...")
print("trust_env=False (прокси отключены)")
print()

try:
    response = session.get(url, headers=headers, timeout=15)
    print(f"Код ответа: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        players = data.get('players', [])
        print(f"✅ УСПЕХ! Найдено игроков: {len(players)}")
        print("\nПервые 5 игроков:")
        for p in players[:5]:
            print(f"  - {p.get('name')} ({p.get('position')})")
    else:
        print(f"❌ Ответ: {response.text[:300]}")
except Exception as e:
    print(f"❌ Ошибка: {e}")