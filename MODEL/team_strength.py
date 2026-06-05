import sqlite3
import os
import numpy as np

def get_db_path():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    return os.path.join(project_root, 'data', 'players.db')

def get_team_strength(team_name, config):
    db_path = get_db_path() # Используем надежный путь
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT form_score, market_value_eur FROM players WHERE team=?", (team_name,))
    players = cursor.fetchall()
    conn.close()
    
    if not players:
        return 50.0 
        
    forms = [p[0] for p in players]
    values = [p[1] for p in players]
    
    avg_form = np.mean(forms)
    log_value = np.mean([np.log10(v + 1) for v in values])
    normalized_value = (log_value / 9) * 100 
    
    w_form = config['model_weights']['player_form']
    w_value = config['model_weights']['market_value']
    
    strength = (avg_form * w_form) + (normalized_value * w_value)
    return min(100, max(0, strength))