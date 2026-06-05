import requests

print("Проверка доступности FBref напрямую...\n")

urls = [
    "https://fbref.com/en/",
    "https://fbref.com/en/squads/9cee3c26/Argentina-Stats",
    "https://fbref.com/en/squads/39b40f87/France-Stats",
]

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

for url in urls:
    try:
        response = requests.get(url, headers=headers, timeout=5)
        print(f"✅ {url.split('/')[-1]}: {response.status_code}")
    except Exception as e:
        print(f"❌ {url.split('/')[-1]}: {e}")