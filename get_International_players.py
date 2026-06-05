import soccerdata as sd
import pandas as pd
import sqlite3
import os
from datetime import datetime, timezone

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(PROJECT_ROOT, 'DATA', 'players.db')
os.makedirs(os.path.join(PROJECT_ROOT, 'DATA'), exist_ok=True)

# Сборные и их основные игроки (можно расширить)
NATIONAL_TEAMS = {
    "Argentina": ["Lionel Messi", "Lautaro Martínez", "Enzo Fernández", "Emiliano Martínez", 
                  "Cristian Romero", "Rodrigo De Paul", "Julián Álvarez", "Alexis Mac Allister",
                  "Nicolás Otamendi", "Ángel Di María", "Leandro Paredes"],
    "France": ["Kylian Mbappé", "Antoine Griezmann", "Olivier Giroud", "Aurélien Tchouaméni",
               "Theo Hernández", "Mike Maignan", "Ibrahima Konaté", "Jules Koundé",
               "Adrien Rabiot", "Ousmane Dembélé", "Randal Kolo Muani"],
    # ... добавьте остальные сборные
}

def find_player_in_big5(player_name):
    """Ищет игрока в топ-5 лигах"""
    fbref = sd.FBref()
    
    big5_leagues = [
        "ENG-Premier League",
        "ESP-La Liga", 
        "ITA-Serie A",
        "GER-Bundesliga",
        "FRA-Ligue 1"
    ]
    
    for league in big5_leagues:
        try:
            stats = fbref.read_player_season_stats(
                league=league,
                season="2024-2025"
            )
            
            # Ищем игрока
            player_data = stats[stats['Player'].str.contains(player_name, case=False)]
            if not player_data.empty:
                return player_data.iloc[0], league
                
        except:
            continue
    
    return None, None

def main():
    print("🔍 Сбор данных об игроках сборных через клубную статистику\n")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Создаем таблицу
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
            league TEXT,
            source_provider TEXT DEFAULT 'fbref-club',
            updated_at TEXT
        )
    """)
    
    now = datetime.now(timezone.utc).isoformat()
    total = 0
    
    for nation, players in NATIONAL_TEAMS.items():
        print(f"\n🇧🇷 {nation}:")
        
        for player_name in players:
            print(f"  🔎 {player_name}...", end=" ")
            
            player_data, league = find_player_in_big5(player_name)
            
            if player_data is not None:
                rating = 6.5 + int(player_data.get('Gls', 0)) * 0.3 + int(player_data.get('Ast', 0)) * 0.2
                rating = round(max(6.0, min(9.5, rating)), 2)
                
                cursor.execute("""
                    INSERT OR REPLACE INTO player_profiles 
                    (team_name, player_name, position, age, appearances, minutes,
                     goals, assists, rating, league, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    nation,
                    player_name,
                    player_data.get('Pos', 'MF'),
                    int(player_data.get('Age', '25').split('-')[0]),
                    int(player_data.get('MP', 0)),
                    int(player_data.get('Min', 0)),
                    int(player_data.get('Gls', 0)),
                    int(player_data.get('Ast', 0)),
                    rating,
                    league,
                    now
                ))
                
                print(f"✅ {league} | Rating: {rating}")
                total += 1
            else:
                print("❌ Не найден")
    
    conn.commit()
    conn.close()
    print(f"\n✅ Добавлено {total} игроков в базу")

if __name__ == "__main__":
    main()