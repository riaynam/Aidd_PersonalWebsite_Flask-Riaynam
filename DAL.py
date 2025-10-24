import sqlite3
from typing import List, Dict, Optional

DB_PATH = 'projects.db'

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db(seed: bool = True):
    """Create the projects table if it doesn't exist. Optionally seed with example rows."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS projects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        imageFileName TEXT
    )
    '''.strip())
    conn.commit()

    if seed:
        # Only insert seed rows if the table is empty
        cur.execute('SELECT COUNT(*) as cnt FROM projects')
        cnt = cur.fetchone()['cnt']
        if cnt == 0:
            sample = [
                ('Sample Project 1', 'This is a sample project description.', 'sample1.jpg'),
                ('Sample Project 2', 'Another example project to show layout.', 'sample2.jpg')
            ]
            cur.executemany('INSERT INTO projects (title, description, imageFileName) VALUES (?, ?, ?)', sample)
            conn.commit()
    conn.close()

def insert_project(title: str, description: str, imageFileName: Optional[str] = None) -> int:
    """Insert a new project and return its id."""
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('INSERT INTO projects (title, description, imageFileName) VALUES (?, ?, ?)',
                (title, description, imageFileName))
    conn.commit()
    project_id = cur.lastrowid
    conn.close()
    return project_id

def get_all_projects() -> List[Dict]:
    conn = get_connection()
    cur = conn.cursor()
    cur.execute('SELECT id, title, description, imageFileName FROM projects ORDER BY id DESC')
    rows = cur.fetchall()
    conn.close()
    return [dict(r) for r in rows]
