import soccerdata as sd
import pandas as pd

print("🔍 Поиск доступных лиг и турниров...\n")

# Инициализируем FBref
fbref = sd.FBref()

# Получаем список всех лиг
leagues = fbref.get_leagues()

print("Доступные лиги:")
print(leagues)

# Ищем международные турниры
print("\n" + "="*50)
print("🔍 Поиск международных турниров (World Cup, Nations, etc.):")
print("="*50)

for league_name in leagues.index:
    if any(word in league_name.upper() for word in ['INT', 'WORLD', 'CUP', 'NATION', 'WC', 'FIFA']):
        print(f"✅ {league_name}")

# Сохраняем полный список
leagues.to_csv('available_leagues.csv')
print("\n📁 Полный список сохранен в available_leagues.csv")