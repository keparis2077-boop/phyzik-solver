import sqlite3
from pathlib import Path

DB_PATH = Path(r'C:\Users\ADMIN\PycharmProjects\phyzik-solver\project\history.db')

# Удаляем старую повреждённую базу
if DB_PATH.exists():
    DB_PATH.unlink()
    print(f"Удалена старая база: {DB_PATH}")

# Создаём новую
conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")

conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        avatar TEXT DEFAULT 'default',
        created_at TEXT NOT NULL,
        xp INTEGER DEFAULT 0,
        coins INTEGER DEFAULT 0,
        streak INTEGER DEFAULT 0
    )
""")

conn.execute("""
    CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        task_id TEXT NOT NULL,
        task_name TEXT NOT NULL,
        inputs TEXT NOT NULL,
        results TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )
""")

conn.commit()
conn.close()
print(f"Создана новая база: {DB_PATH}")
