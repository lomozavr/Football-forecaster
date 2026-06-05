import requests
from bs4 import BeautifulSoup

def get_player_value_and_age(tm_url):
    """Получает рыночную стоимость и возраст."""
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
    }
    try:
        response = requests.get(tm_url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Парсинг возраста (примерный селектор)
        age_elem = soup.find('span', class_='info-table__content--bold')
        age = int(age_elem.text.strip().split()[0]) if age_elem else 25
        
        # Парсинг стоимости (примерный селектор)
        value_elem = soup.find('a', class_='data-header__market-value')
        value_text = value_elem.text.strip() if value_elem else "€10.00m"
        
        # Преобразование строки типа "€50.00m" в число
        value_str = value_text.replace('€', '').replace('m', '').strip()
        market_value = float(value_str) * 1_000_000
        
        return {"age": age, "market_value": market_value}
    except Exception as e:
        print(f"Ошибка парсинга Transfermarkt: {e}")
        return {"age": 25, "market_value": 10_000_000} # Fallback