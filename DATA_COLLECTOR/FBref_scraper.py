import requests
from bs4 import BeautifulSoup
import time

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36'
}

def get_player_recent_stats(fbref_url):
    """Парсит последние 5 матчей игрока для оценки формы."""
    try:
        response = requests.get(fbref_url, headers=HEADERS)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # FBref хранит таблицы внутри комментариев, нужен специальный парсинг
        # Это упрощенный пример. В реальности нужно искать таблицу 'scout' или 'matchlogs'
        ratings = []
        # Заглушка: имитация извлечения рейтингов
        # В реальности: soup.find('table', {'id': 'matchlogs'}) ...
        
        return {
            "avg_rating": 7.2, # Заглушка
            "goals_last_5": 2,
            "assists_last_5": 1
        }
    except Exception as e:
        print(f"Ошибка парсинга FBref: {e}")
        return None