import os
import sys

from flask import Flask, jsonify, render_template, request

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)

if project_root not in sys.path:
    sys.path.append(project_root)

from DATA_COLLECTOR.api_service import build_match_prediction, football_data_service, load_config

app = Flask(__name__, template_folder=os.path.join(current_dir, "templates"))


@app.route("/")
def index():
    config = load_config()
    teams = (
        config.get("tournaments", {})
        .get("World_Cup_2026", {})
        .get("teams", [])
    )
    return render_template("index.html", teams=teams)


@app.route("/api/predict", methods=["POST"])
def api_predict():
    data = request.get_json(silent=True) or {}
    team_a = data.get("team_a")
    team_b = data.get("team_b")
    is_knockout = bool(data.get("is_knockout", False))
    force_refresh = bool(data.get("force_refresh", False))

    if not team_a or not team_b or team_a == team_b:
        return jsonify({"error": "Выберите две разные команды"}), 400

    try:
        result = build_match_prediction(
            team_a=team_a,
            team_b=team_b,
            is_knockout=is_knockout,
            force_refresh=force_refresh,
        )
        return jsonify(result)
    except Exception as exc:
        return jsonify({"error": f"Не удалось построить прогноз: {exc}"}), 500


@app.route("/api/refresh", methods=["POST"])
def api_refresh():
    data = request.get_json(silent=True) or {}
    team = data.get("team")

    if not team:
        return jsonify({"error": "Укажите команду"}), 400

    try:
        snapshot = football_data_service().build_team_snapshot(team, force_refresh=True)
        return jsonify(
            {
                "team": snapshot.team,
                "updated_at": snapshot.updated_at,
                "top15": [
                    {
                        "name": player.name,
                        "position": player.position,
                        "selection_score": round(player.selection_score, 1),
                        "match_utility": round(player.match_utility, 1),
                    }
                    for player in snapshot.top15
                ],
            }
        )
    except Exception as exc:
        return jsonify({"error": f"Не удалось обновить данные: {exc}"}), 500


if __name__ == "__main__":
    db_path = os.path.join(project_root, "DATA", "players.db")
    if not os.path.exists(db_path):
        from DATA.Init_db import init_db

        init_db()

    print("Запуск сервера на http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
