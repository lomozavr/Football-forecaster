import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

# Топ-20 игроков каждой сборной (на основе реальных составов)
TEAMS_DATA = {
    "Argentina": {
        "GK": [("Emiliano Martínez", 31, 9.0)],
        "DF": [("Cristian Romero", 26, 8.5), ("Nicolás Otamendi", 36, 7.5),
               ("Nahuel Molina", 26, 7.5), ("Nicolás Tagliafico", 31, 7.0)],
        "MF": [("Enzo Fernández", 23, 8.0), ("Rodrigo De Paul", 30, 7.5),
               ("Alexis Mac Allister", 25, 8.0), ("Leandro Paredes", 30, 7.0)],
        "FW": [("Lionel Messi", 37, 9.5), ("Lautaro Martínez", 26, 8.5),
               ("Julián Álvarez", 24, 8.5), ("Ángel Di María", 36, 8.0)]
    },
    "France": {
        "GK": [("Mike Maignan", 29, 8.5)],
        "DF": [("Theo Hernández", 27, 8.0), ("Ibrahima Konaté", 25, 8.0),
               ("Jules Koundé", 26, 7.5), ("William Saliba", 23, 8.5)],
        "MF": [("Aurélien Tchouaméni", 24, 8.0), ("Adrien Rabiot", 29, 7.5),
               ("Eduardo Camavinga", 22, 7.5), ("Youssouf Fofana", 25, 7.0)],
        "FW": [("Kylian Mbappé", 26, 9.5), ("Antoine Griezmann", 33, 8.5),
               ("Ousmane Dembélé", 27, 8.0), ("Randal Kolo Muani", 25, 7.5)]
    },
    # Добавьте другие сборные...
}

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS player_profiles (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        team_name TEXT,
        player_name TEXT,
        position TEXT,
        age INTEGER,
        rating REAL,
        attack_utility REAL,
        defense_utility REAL,
        match_utility REAL,
        source_provider TEXT DEFAULT 'manual-input'
    )
""")

total = 0
for team, positions in TEAMS_DATA.items():
    for pos, players in positions.items():
        for name, age, rating in players:
            cursor.execute("""
                INSERT INTO player_profiles 
                (team_name, player_name, position, age, rating,
                 attack_utility, defense_utility, match_utility)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (team, name, pos, age, rating,
                  rating*10, rating*10, rating*10))
            total += 1

conn.commit()
conn.close()
print(f"✅ Создана база с {total} игроками")