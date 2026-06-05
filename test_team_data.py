import soccerdata as sd
import pandas as pd

print("🧪 Тест загрузки данных сборной...\n")

# Пробуем разные варианты лиг для международных матчей
league_options = [
    "INT-World Cup",
    "INT-World Cup Qualifying", 
    "INT-Nations League",
    "INT-Friendly",
    "INT-Copa America",
    "INT-European Championship",
]

fbref = sd.FBref()

for league in league_options:
    try:
        print(f"Пробуем лигу: {league}")
        
        # Пробуем получить статистику игроков
        stats = fbref.read_player_season_stats(
            league=league,
            season="2024-2025"
        )
        
        if not stats.empty:
            print(f"✅ Успешно! Найдено {len(stats)} записей")
            print("Первые 5 строк:")
            print(stats.head())
            
            # Ищем конкретные сборные
            teams = stats['Squad'].unique()
            print(f"\nДоступные команды ({len(teams)}):")
            print(teams[:20])  # Первые 20 команд
            
            # Сохраняем для анализа
            stats.to_csv(f'test_{league.replace(" ", "_")}.csv')
            break
            
    except Exception as e:
        print(f"❌ {league}: {e}\n")
        continue

print("\n✅ Тестирование завершено")