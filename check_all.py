import soccerdata as sd
import pandas as pd

print("=" * 60)
print("ДИАГНОСТИКА SOCCERDATA/FBref")
print("=" * 60)

fbref = sd.FBref()

# 1. Версия и настройки
print("\n1️⃣ Инициализация успешна")

# 2. Доступные лиги
print("\n2️⃣ Доступные лиги:")
try:
    leagues = fbref.get_leagues()
    print(f"   Всего лиг: {len(leagues)}")
    
    # Ищем международные
    int_leagues = [l for l in leagues.index if any(w in l.upper() for w in ['INT', 'WORLD', 'CUP', 'NATION', 'FIFA'])]
    if int_leagues:
        print(f"   Найдены международные лиги ({len(int_leagues)}):")
        for l in int_leagues:
            print(f"     ✅ {l}")
    else:
        print("   ⚠️ Международные лиги не найдены")
        print("   Примеры лиг:")
        for l in list(leagues.index)[:10]:
            print(f"     • {l}")
except Exception as e:
    print(f"   ❌ Ошибка: {e}")

# 3. Доступные сезоны
print("\n3️⃣ Доступные сезоны:")
try:
    seasons = fbref.get_seasons()
    print(f"   Всего сезонов: {len(seasons) if hasattr(seasons, '__len__') else 'N/A'}")
    print(f"   Пример: {seasons[:5] if hasattr(seasons, '__getitem__') else seasons}")
except Exception as e:
    print(f"   ❌ Ошибка: {e}")

# 4. Пробуем загрузить данные
print("\n4️⃣ Тест загрузки данных:")

test_cases = [
    ("ENG-Premier League", "2024-2025"),
    ("INT-World Cup", "2022"),
    ("INT-Nations League", "2024-2025"),
]

for league, season in test_cases:
    try:
        stats = fbref.read_player_season_stats(league=league, season=season)
        if not stats.empty:
            print(f"   ✅ {league} ({season}): {len(stats)} записей")
            print(f"      Команды: {stats['Squad'].unique()[:5]}...")
        else:
            print(f"   ⚠️ {league} ({season}): пустой датафрейм")
    except Exception as e:
        print(f"   ❌ {league} ({season}): {str(e)[:100]}")

print("\n" + "=" * 60)
print("ДИАГНОСТИКА ЗАВЕРШЕНА")
print("=" * 60)