import sqlite3

def connect():
    return sqlite3.connect("database.db")

def init():
    conn = connect()
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS videos (
        id INTEGER PRIMARY KEY,
        url TEXT UNIQUE,
        hash TEXT UNIQUE,
        path TEXT,
        score REAL,
        status TEXT,
        retries INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP
    )
    """)

    c.execute("""
    CREATE TABLE IF NOT EXISTS schedule (
        id INTEGER PRIMARY KEY,
        video_id INTEGER,
        scheduled_time TIMESTAMP,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()