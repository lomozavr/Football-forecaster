import sqlite3
from .fbref_scraper import get_player_recent_stats
from .transfermarkt_scraper import get_player_value_and_age

def update_team_squad(team_name, player_list):
    """
    player_list: список словарей [{'name': 'Mbappe', 'fbref_url': '...', 'tm_url': '...'}, ...]
    """
    conn = sqlite3.connect('data/players.db')
    cursor = conn.cursor()
    
    for player in player_list:
        tm_data = get_player_value_and_age(player['tm_url'])
        fbref_data = get_player_recent_stats(player['fbref_url'])
        
        # Упрощенный расчет формы на основе рейтинга
        form_score = fbref_data['avg_rating'] * 10 if fbref_data else 70.0 
        
        cursor.execute('''
            INSERT OR REPLACE INTO players (name, team, age, market_value_eur, form_score, position)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (player['name'], team_name, tm_data['age'], tm_data['market_value'], form_score, 'FW'))
        
    conn.commit()
    conn.close()
    print(f"Состав команды {team_name} обновлен.")