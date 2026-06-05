import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.execute("PRAGMA table_info(player_profiles)")
existing = [row[1] for row in cur.fetchall()]

if 'updated_at' not in existing:
    cur.execute("ALTER TABLE player_profiles ADD COLUMN updated_at TEXT")
    print("✅ Добавлена колонка updated_at")
else:
    print("⏭️ Колонка updated_at уже существует")

conn.commit()
conn.close()