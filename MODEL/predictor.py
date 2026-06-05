import yaml
import os
from .team_strength import get_team_strength
from .context import calculate_context_modifier

def load_config():
    # Надежный путь к config.yaml
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    config_path = os.path.join(project_root, 'data', 'config.yaml')
    
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

# ... остальной код predictor.py остается без изменений ...
def predict_match(team_a, team_b, is_knockout=False, team_a_home=False):
    config = load_config()
    
    strength_a = get_team_strength(team_a, config)
    strength_b = get_team_strength(team_b, config)
    
    ctx_mod_a = calculate_context_modifier(team_a_home, is_knockout, config)
    ctx_mod_b = calculate_context_modifier(False, is_knockout, config) # team_b всегда "в гостях" в этой упрощенной модели
    
    final_score_a = strength_a * ctx_mod_a
    final_score_b = strength_b * ctx_mod_b
    
    total = final_score_a + final_score_b
    
    prob_a = (final_score_a / total) * 100
    prob_b = (final_score_b / total) * 100
    prob_draw = 100 - abs(prob_a - prob_b) * 0.8 # Упрощенная формула ничьей
    
    # Нормализация вероятностей до 100%
    total_prob = prob_a + prob_b + prob_draw
    prob_a = (prob_a / total_prob) * 100
    prob_b = (prob_b / total_prob) * 100
    prob_draw = (prob_draw / total_prob) * 100
    
    return {
        "team_a": team_a,
        "team_b": team_b,
        "probabilities": {
            "win_a": round(prob_a, 1),
            "draw": round(prob_draw, 1),
            "win_b": round(prob_b, 1)
        },
        "strength_scores": {
            "team_a": round(final_score_a, 1),
            "team_b": round(final_score_b, 1)
        }
    }