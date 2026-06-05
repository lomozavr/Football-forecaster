import os
import sys
import sqlite3
import random
from flask import Flask, jsonify, render_template, request

# Настройка путей
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
DB_PATH = os.path.join(project_root, "DATA", "players.db")

app = Flask(__name__, template_folder=os.path.join(current_dir, "templates"))

def get_db_connection():
    """Подключение к базе данных"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_all_teams():
    """Получить список всех команд"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT team_name FROM player_profiles ORDER BY team_name")
    teams = [row[0] for row in cursor.fetchall()]
    conn.close()
    return teams

def get_team_strength(team_name):
    """Получить силу команды"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT attack_strength, defense_strength, form_strength
        FROM team_profiles WHERE team_name = ?
    """, (team_name,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        return {
            "attack": row[0],
            "defense": row[1],
            "form": row[2],
            "overall": (row[0] + row[1] + row[2]) / 3
        }
    return None

def get_team_players(team_name, limit=11):
    """Получить игроков команды"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT player_name, position, age, rating, attack_utility, defense_utility, match_utility
        FROM player_profiles 
        WHERE team_name = ?
        ORDER BY rating DESC
        LIMIT ?
    """, (team_name, limit))
    players = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return players

def predict_match(team_a, team_b, is_knockout=False):
    """Прогноз матча"""
    strength_a = get_team_strength(team_a)
    strength_b = get_team_strength(team_b)
    
    if not strength_a or not strength_b:
        return None
    
    # Расчет сил
    power_a = strength_a['attack'] * 0.4 + strength_a['defense'] * 0.3 + strength_a['form'] * 0.3
    power_b = strength_b['attack'] * 0.4 + strength_b['defense'] * 0.3 + strength_b['form'] * 0.3
    
    # Случайность (умеренная — не переворачивает фаворита)
    power_a += random.uniform(-2, 2)
    power_b += random.uniform(-2, 2)
    
    # Голы
    goals_a = max(0, round(power_a / 10 + random.uniform(-0.5, 0.5)))
    goals_b = max(0, round(power_b / 10 + random.uniform(-0.5, 0.5)))
    
    # Вероятности
    diff = power_a - power_b
    prob_a = round(1 / (1 + 10 ** (-diff / 15)) * 100, 1)
    prob_b = round(1 / (1 + 10 ** (diff / 15)) * 100, 1)
    prob_draw = round(100 - prob_a - prob_b, 1)
    
    # Дополнительное время для плей-офф при ничьей
    extra_time = None
    if is_knockout and goals_a == goals_b:
        et_goals_a = random.randint(0, 1)
        et_goals_b = random.randint(0, 1)
        if et_goals_a != et_goals_b:
            goals_a += et_goals_a
            goals_b += et_goals_b
            extra_time = f"{et_goals_a}-{et_goals_b}"
        else:
            # Пенальти
            pen_winner = team_a if random.random() > 0.5 else team_b
            extra_time = f"Пенальти: {pen_winner}"
    
    # Игроки
    players_a = get_team_players(team_a, 3)
    players_b = get_team_players(team_b, 3)
    
    return {
        "team_a": team_a,
        "team_b": team_b,
        "score": f"{goals_a} - {goals_b}",
        "goals_a": goals_a,
        "goals_b": goals_b,
        "probabilities": {
            "team_a_win": prob_a,
            "draw": prob_draw,
            "team_b_win": prob_b
        },
        "power": {
            "team_a": round(power_a, 1),
            "team_b": round(power_b, 1)
        },
        "extra_time": extra_time,
        "stars_a": [{"name": p['player_name'], "rating": p['rating']} for p in players_a],
        "stars_b": [{"name": p['player_name'], "rating": p['rating']} for p in players_b],
        "is_knockout": is_knockout
    }

# ═══════════════════════════════════════════
# МАРШРУТЫ
# ═══════════════════════════════════════════

@app.route("/")
def index():
    """Главная страница"""
    teams = get_all_teams()
    return render_template("index.html", teams=teams)

@app.route("/api/predict", methods=["POST"])
def api_predict():
    """API для прогноза матча"""
    data = request.get_json(silent=True) or {}
    team_a = data.get("team_a", "").strip()
    team_b = data.get("team_b", "").strip()
    is_knockout = data.get("is_knockout", False)
    
    if not team_a or not team_b:
        return jsonify({"error": "Выберите две команды"}), 400
    
    if team_a == team_b:
        return jsonify({"error": "Выберите разные команды"}), 400
    
    result = predict_match(team_a, team_b, is_knockout)
    
    if not result:
        return jsonify({"error": "Не удалось построить прогноз"}), 500
    
    return jsonify(result)

@app.route("/api/teams")
def api_teams():
    """Список всех команд"""
    teams = get_all_teams()
    return jsonify({"teams": teams})

@app.route("/api/team/<team_name>")
def api_team_info(team_name):
    """Информация о команде"""
    strength = get_team_strength(team_name)
    players = get_team_players(team_name)
    
    if not strength:
        return jsonify({"error": "Команда не найдена"}), 404
    
    return jsonify({
        "team": team_name,
        "strength": strength,
        "players": players
    })

if __name__ == "__main__":
    # Проверка базы данных
    if not os.path.exists(DB_PATH):
        print(f"❌ База данных не найдена: {DB_PATH}")
        print("Запустите сначала: python worldcup_2026_full_db.py")
        sys.exit(1)
    
    print("=" * 50)
    print("  ⚽ ПРОГНОЗАТОР ЧМ-2026")
    print("=" * 50)
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(DISTINCT team_name) FROM player_profiles")
    teams_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM player_profiles")
    players_count = cursor.fetchone()[0]
    conn.close()
    
    print(f"  📊 Команд в базе: {teams_count}")
    print(f"  👥 Игроков в базе: {players_count}")
    print(f"  🌐 Сервер: http://127.0.0.1:5000")
    print("=" * 50)
    
    app.run(debug=True, port=5000)