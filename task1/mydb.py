import sqlite3
from datetime import datetime

DB = "data.db"

def init_db():
    conn = sqlite3.connect(DB)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS compressions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        width INTEGER,
        height INTEGER,
        original_size INTEGER,
        compressed_size INTEGER,
        ratio REAL,
        timestamp TEXT
    )
    """)

    conn.commit()
    conn.close()