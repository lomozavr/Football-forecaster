import requests

# Тестируем поиск команды
team = "Argentina"
url_search = f"https://www.thesportsdb.com/api/v1/json/3/searchteams.php?t={team}"

print(f"1. Ищем команду: {team}")
response = requests.get(url_search)
data = response.json()

if data.get("teams"):
    team_id = data["teams"][0]["idTeam"]
    team_name = data["teams"][0]["strTeam"]
    print(f"   ✅ УСПЕХ! Найдена команда: {team_name} (ID: {team_id})")
    
    # Тестируем получение игроков
    print(f"\n2. Загружаем игроков для ID: {team_id}")
    url_players = f"https://www.thesportsdb.com/api/v1/json/3/lookup_all_players.php?id={team_id}"
    resp_players = requests.get(url_players)
    players_data = resp_players.json()
    
    if players_data.get("player"):
        players = players_data["player"]
        print(f"   ✅ УСПЕХ! Найдено игроков: {len(players)}")
        print("   Первые 5 игроков:")
        for p in players[:5]:
            print(f"   - {p.get('strPlayer')} ({p.get('strPosition')})")
    else:
        print("   ❌ ОШИБКА: Игроки не найдены. Ответ API:", players_data)
else:
    print("   ❌ ОШИБКА: Команда не найдена. Ответ API:", data)