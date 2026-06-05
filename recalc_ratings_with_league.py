import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Пересчитываем рейтинги для всех игроков, у которых minutes > 0
cur.execute("""
    UPDATE player_profiles
    SET rating = ROUND(MIN(9.5, MAX(6.0, 
            6.5 + (goals * COALESCE(league_strength, 0.7)) * 0.3 
                + (assists * COALESCE(league_strength, 0.7)) * 0.2 
                + MIN(CAST(minutes AS REAL)/1000, 2) * 0.1 * COALESCE(league_strength, 0.7)
        )), 2),
        attack_utility = ROUND(MIN(9.5, MAX(6.0, 
            6.5 + (goals * COALESCE(league_strength, 0.7)) * 0.3 
                + (assists * COALESCE(league_strength, 0.7)) * 0.2 
                + MIN(CAST(minutes AS REAL)/1000, 2) * 0.1 * COALESCE(league_strength, 0.7)
        )) * 10 + (goals * COALESCE(league_strength, 0.7)) * 2 
                 + (assists * COALESCE(league_strength, 0.7)), 1),
        defense_utility = ROUND(MIN(9.5, MAX(6.0, 
            6.5 + (goals * COALESCE(league_strength, 0.7)) * 0.3 
                + (assists * COALESCE(league_strength, 0.7)) * 0.2 
                + MIN(CAST(minutes AS REAL)/1000, 2) * 0.1 * COALESCE(league_strength, 0.7)
        )) * 10, 1),
        match_utility = (attack_utility + defense_utility) / 2
    WHERE minutes > 0
""")

conn.commit()
conn.close()
print("✅ Рейтинги пересчитаны с учётом league_strength.")