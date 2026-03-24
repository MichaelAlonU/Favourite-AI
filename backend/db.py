import sqlite3
import datetime

DB_NAME = "logs.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            provider TEXT,
            model TEXT,
            question TEXT,
            answer TEXT,
            latency_ms INTEGER,
            created_at TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_log(provider, model, question, answer, latency_ms):
    try:
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute(
            "INSERT INTO logs (provider, model, question, answer, latency_ms, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (provider, model, question, answer, latency_ms,
             datetime.datetime.now().isoformat())
        )
        conn.commit()
    except Exception as e:
        print("DB ERROR:", e)
    finally:
        conn.close()
