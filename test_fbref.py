import soccerdata as sd

print("Проверяем доступные лиги FBref...")
fbref = sd.FBref()
leagues = fbref.get_leagues()
print(leagues)