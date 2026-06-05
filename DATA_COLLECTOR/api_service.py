import os
import sqlite3
import math
import random
import sys
from datetime import datetime, timezone

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(PROJECT_ROOT, "DATA")
DB_PATH = os.path.join(DATA_DIR, "players.db")

if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from MODEL.team_base import team_factor

# Weight of the absolute national-team (Elo) anchor added on top of the
# squad-derived power. Keeps clearly stronger nations ahead regardless of
# which 15 players happen to be selected.
TEAM_ANCHOR_WEIGHT = 18.0

def _now_utc():
    return datetime.now(timezone.utc).isoformat()

def _clamp(value, low, high):
    return max(low, min(high, value))

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def load_config():
    """Загружает список команд из базы данных"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT team_name FROM player_profiles ORDER BY team_name")
    teams = [row[0] for row in cursor.fetchall()]
    conn.close()
    return {
        "tournaments": {
            "World_Cup_2026": {
                "teams": teams
            }
        }
    }

def get_team_strength(team_name):
    """Получает силу команды из базы (устаревшая, оставлена для совместимости)"""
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
    return {"attack": 50.0, "defense": 50.0, "form": 50.0, "overall": 50.0}

def get_team_players(team_name):
    """Получает игроков команды из базы, включая league_strength (уже учтённую в utility)"""
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT player_name, position, age, rating,
               attack_utility, defense_utility, match_utility,
               COALESCE(league_strength, 0.7) AS league_strength,
               COALESCE(form_factor, 1.0) AS form_factor
        FROM player_profiles 
        WHERE team_name = ?
        ORDER BY rating DESC
    """, (team_name,))
    players = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return players

class FootballDataService:
    def predict_match(self, team_a, team_b, is_knockout=False, force_refresh=False):
        # Получаем топ-15 игроков по рейтингу
        players_a = get_team_players(team_a)[:15]
        players_b = get_team_players(team_b)[:15]

        # league_strength is already baked into attack/defense utilities by
        # MODEL.recompute_ratings, so we no longer re-multiply by it here.
        # form_factor (recent-form multiplier, default 1.0) is applied to both
        # attack and defense.
        def avg_util(players, key):
            if not players:
                return 50.0
            return sum(p[key] * p.get('form_factor', 1.0) for p in players) / len(players)

        attack_a = avg_util(players_a, 'attack_utility')
        attack_b = avg_util(players_b, 'attack_utility')

        defense_a = avg_util(players_a, 'defense_utility')
        defense_b = avg_util(players_b, 'defense_utility')

        # Форма = среднее между атакой и защитой
        form_a = (attack_a + defense_a) / 2
        form_b = (attack_b + defense_b) / 2

        # Общая мощность команды
        power_a = attack_a * 0.4 + defense_a * 0.3 + form_a * 0.3
        power_b = attack_b * 0.4 + defense_b * 0.3 + form_b * 0.3

        # ---- Абсолютный якорь силы сборной (Elo) ----
        power_a += team_factor(team_a) * TEAM_ANCHOR_WEIGHT
        power_b += team_factor(team_b) * TEAM_ANCHOR_WEIGHT

        # ---- Бонус домашнего поля для хозяев турнира ----
        HOME_TEAMS = {"Mexico", "USA", "Canada"}
        if team_a in HOME_TEAMS:
            power_a += 5.0
        if team_b in HOME_TEAMS:
            power_b += 5.0

        # ---- Небольшой случайный шум (не переворачивает фаворита) ----
        power_a += random.uniform(-0.5, 0.5)
        power_b += random.uniform(-0.5, 0.5)

        # ---- Ожидаемые голы (xG) ----
        lambda_a = max(0.1, power_a / 10.0)
        lambda_b = max(0.1, power_b / 10.0)

        # ---- Коэффициент осторожности для плей-офф (можно закомментировать) ----
        if is_knockout:
            lambda_a *= 0.85
            lambda_b *= 0.85

        # ---- Вероятности через распределение Пуассона ----
        win_a, draw, win_b = self._poisson_probabilities(lambda_a, lambda_b)

        # ---- Топ-игроки для отображения (с учётом league_strength) ----
        top_a = [{
            "name": p['player_name'],
            "position": p['position'],
            "selection_score": round(p['match_utility'], 1),
            "match_utility": round(p['match_utility'] * p.get('form_factor', 1.0), 1)
        } for p in players_a]
        top_b = [{
            "name": p['player_name'],
            "position": p['position'],
            "selection_score": round(p['match_utility'], 1),
            "match_utility": round(p['match_utility'] * p.get('form_factor', 1.0), 1)
        } for p in players_b]

        return {
            "team_a": team_a,
            "team_b": team_b,
            "probabilities": {
                "win_a": round(win_a * 100, 1),
                "draw": round(draw * 100, 1),
                "win_b": round(win_b * 100, 1)
            },
            "expected_goals": {
                "team_a": round(lambda_a, 2),
                "team_b": round(lambda_b, 2)
            },
            "strength_scores": {
                "team_a": round(power_a, 1),
                "team_b": round(power_b, 1)
            },
            "top_players": {
                "team_a": top_a,
                "team_b": top_b
            }
        }

    def build_team_snapshot(self, team_name, force_refresh=False):
        """Создаёт снимок команды для API обновления (заглушка)"""
        strength = get_team_strength(team_name)
        players = get_team_players(team_name)

        class PlayerStub:
            def __init__(self, p):
                self.name = p['player_name']
                self.position = p['position']
                self.selection_score = p['match_utility']
                self.match_utility = p['match_utility']

        class TeamSnapshot:
            def __init__(self):
                self.team = team_name
                self.updated_at = _now_utc()
                self.top15 = [PlayerStub(p) for p in players[:15]]

        return TeamSnapshot()

    def _poisson_probability(self, lmbda, goals):
        return math.exp(-lmbda) * (lmbda ** goals) / math.factorial(goals)

    def _poisson_probabilities(self, lambda_a, lambda_b, max_goals=6):
        win_a = draw = win_b = 0.0
        for ga in range(max_goals + 1):
            pa = self._poisson_probability(lambda_a, ga)
            for gb in range(max_goals + 1):
                pb = self._poisson_probability(lambda_b, gb)
                p = pa * pb
                if ga > gb:
                    win_a += p
                elif ga == gb:
                    draw += p
                else:
                    win_b += p
        total = win_a + draw + win_b
        return (win_a/total, draw/total, win_b/total) if total > 0 else (0.33, 0.34, 0.33)

def football_data_service():
    return FootballDataService()

def build_match_prediction(team_a, team_b, is_knockout=False, force_refresh=False):
    return football_data_service().predict_match(team_a, team_b, is_knockout, force_refresh)