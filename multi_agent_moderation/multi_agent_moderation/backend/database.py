import sqlite3

DB_FILE = "tasks.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        content TEXT NOT NULL,
        status TEXT DEFAULT 'pending',
        result TEXT
    )
    """)
    conn.commit()
    conn.close()

def add_task(content):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (content) VALUES (?)", (content,))
    conn.commit()
    conn.close()

def get_pending_tasks():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT id, content FROM tasks WHERE status='pending'")
    tasks = cursor.fetchall()
    conn.close()
    return tasks

def update_task_result(task_id, result, status="done"):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET result=?, status=? WHERE id=?", (result, status, task_id))
    conn.commit()
    conn.close()
