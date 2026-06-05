import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'DATA', 'players.db')

columns_to_add = [
    "appearances INTEGER DEFAULT 0",
    "starts INTEGER DEFAULT 0",
    "minutes INTEGER DEFAULT 0",
    "goals INTEGER DEFAULT 0",
    "assists INTEGER DEFAULT 0",
]

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

# Узнаём уже существующие колонки
cur.execute("PRAGMA table_info(player_profiles)")
existing = [row[1] for row in cur.fetchall()]

for col_def in columns_to_add:
    col_name = col_def.split()[0]
    if col_name not in existing:
        cur.execute(f"ALTER TABLE player_profiles ADD COLUMN {col_def}")
        print(f"✅ Добавлена колонка {col_name}")
    else:
        print(f"⏭️  Колонка {col_name} уже существует")

conn.commit()
conn.close()
print("\nГотово. Теперь можно запускать paste_team.py")