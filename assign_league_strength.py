import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')

# Сопоставление клуба → сила лиги (примеры)
CLUB_STRENGTH = {
    "Manchester United": 1.0,
    "Manchester City": 1.0,
    "Liverpool": 1.0,
    "Arsenal": 1.0,
    "Chelsea": 1.0,
    "Real Madrid": 1.0,
    "Barcelona": 1.0,
    "Atlético Madrid": 1.0,
    "Bayern Munich": 1.0,
    "Borussia Dortmund": 1.0,
    "Paris Saint-Germain": 1.0,
    "Juventus": 0.95,
    "Inter Milan": 0.95,
    "AC Milan": 0.95,
    "Napoli": 0.95,
    "Ajax": 0.9,
    "Benfica": 0.9,
    "Porto": 0.9,
    "Sporting CP": 0.9,
    "PSV Eindhoven": 0.9,
    "Feyenoord": 0.9,
    "RB Leipzig": 0.95,
    "Bayer Leverkusen": 0.95,
    "Seattle Sounders": 0.8,
    "LA Galaxy": 0.8,
    "Al Ahly": 0.7,
    "Orlando Pirates": 0.5,
    "Mamelodi Sundowns": 0.5,
    # ... можно дополнить
}

def assign_strength():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    # Для всех игроков, у которых клуб известен
    cur.execute("SELECT player_name, team_name, club FROM player_profiles WHERE club != ''")
    for name, team, club in cur.fetchall():
        strength = CLUB_STRENGTH.get(club, 0.7)   # если клуб не найден в словаре, даём 0.7
        cur.execute("UPDATE player_profiles SET league_strength = ? WHERE team_name = ? AND player_name = ?",
                    (strength, team, name))
    # Для остальных (клуб неизвестен) оставляем 0.7 (уже стоит по умолчанию)
    conn.commit()
    conn.close()
    print("Сила лиг назначена.")

if __name__ == "__main__":
    assign_strength()