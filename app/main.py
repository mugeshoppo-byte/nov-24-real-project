import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "database", "app.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    return conn


def add_task(title):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    conn.commit()
    conn.close()
    print(f"Task added: {title}")


def list_tasks():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, status FROM tasks")
    rows = cursor.fetchall()
    conn.close()

    print("\n--- Tasks in DB ---")
    if not rows:
        print("No tasks found yet.")
    for row in rows:
        print(f"[{row[0]}] {row[1]} ({row[2]})")


if __name__ == "__main__":
    add_task("Learn Linux networking & AWS IAM")
    add_task("Build Docker image for app")
    list_tasks()
