import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'players.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # --- Новые таблицы для api_service ---
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS api_cache (
            cache_key TEXT PRIMARY KEY, provider TEXT NOT NULL,
            endpoint TEXT NOT NULL, request_hash TEXT NOT NULL,
            response_json TEXT NOT NULL, status_code INTEGER NOT NULL,
            fetched_at TEXT NOT NULL, expires_at TEXT NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS api_usage (
            provider TEXT NOT NULL, day_key TEXT NOT NULL,
            request_count INTEGER NOT NULL DEFAULT 0,
            request_limit INTEGER NOT NULL DEFAULT 0,
            updated_at TEXT NOT NULL,
            PRIMARY KEY (provider, day_key)
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS team_profiles (
            team_name TEXT PRIMARY KEY, source_provider TEXT NOT NULL,
            attack_strength REAL NOT NULL DEFAULT 50,
            defense_strength REAL NOT NULL DEFAULT 50,
            form_strength REAL NOT NULL DEFAULT 50,
            updated_at TEXT NOT NULL
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS player_profiles (
            team_name TEXT NOT NULL, player_name TEXT NOT NULL,
            position TEXT NOT NULL, age INTEGER,
            appearances REAL NOT NULL DEFAULT 0, starts REAL NOT NULL DEFAULT 0,
            minutes REAL NOT NULL DEFAULT 0, rating REAL NOT NULL DEFAULT 0,
            goals REAL NOT NULL DEFAULT 0, assists REAL NOT NULL DEFAULT 0,
            shots REAL NOT NULL DEFAULT 0, key_passes REAL NOT NULL DEFAULT 0,
            tackles REAL NOT NULL DEFAULT 0, interceptions REAL NOT NULL DEFAULT 0,
            clean_sheets REAL NOT NULL DEFAULT 0, availability REAL NOT NULL DEFAULT 1,
            selection_score REAL NOT NULL DEFAULT 0, attack_utility REAL NOT NULL DEFAULT 0,
            defense_utility REAL NOT NULL DEFAULT 0, match_utility REAL NOT NULL DEFAULT 0,
            source_provider TEXT NOT NULL, updated_at TEXT NOT NULL,
            club TEXT DEFAULT '',
            market_value_eur REAL DEFAULT 0,
            league_strength REAL DEFAULT 0.6,
            form_factor REAL DEFAULT 1.0,
            PRIMARY KEY (team_name, player_name)
        )
    ''')
    # Последние матчи игроков для расчёта формы (form_factor)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS player_matches (
            team_name TEXT NOT NULL, player_name TEXT NOT NULL,
            match_date TEXT NOT NULL, opponent TEXT,
            opponent_strength REAL DEFAULT 0.5,
            minutes INTEGER DEFAULT 0, rating REAL DEFAULT 0,
            goals INTEGER DEFAULT 0, assists INTEGER DEFAULT 0,
            PRIMARY KEY (team_name, player_name, match_date)
        )
    ''')
    
    # --- Старые таблицы (для совместимости) ---
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS players (
            id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, team TEXT,
            age INTEGER, market_value_eur INTEGER, form_score REAL, position TEXT
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS matches (
            id INTEGER PRIMARY KEY AUTOINCREMENT, player_id INTEGER,
            date TEXT, rating REAL, goals INTEGER, assists INTEGER,
            FOREIGN KEY(player_id) REFERENCES players(id)
        )
    ''')
    
    conn.commit()
    conn.close()
    print("✅ База данных инициализирована (все таблицы созданы).")

if __name__ == "__main__":
    init_db()