import soccerdata as sd

print("🔍 Проверка доступных сезонов FBref...\n")

fbref = sd.FBref()

print("Доступные сезоны для международных турниров:")
try:
    seasons = fbref.get_seasons()
    print(seasons)
except Exception as e:
    print(f"Ошибка: {e}")