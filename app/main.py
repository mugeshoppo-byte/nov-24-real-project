import logging
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "database", "app.db")
LOG_PATH = os.path.join(BASE_DIR, "..", "logs", "app.log")

logging.basicConfig(
    filename=LOG_PATH,
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)


def get_connection():
    return sqlite3.connect(DB_PATH)


def add_task(title):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    conn.commit()
    conn.close()
    logging.info(f"Task added: '{title}'")
    print(f"Added: {title}")


def list_tasks():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, status FROM tasks")
    rows = cursor.fetchall()
    conn.close()

    print("\n--- CloudOps Tasks ---")
    if not rows:
        print("No tasks found.")
    for row in rows:
        print(f"[{row[0]}] {row[1]} -> {row[2]}")


def complete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET status = 'done' WHERE id = ?", (task_id,))
    updated = cursor.rowcount
    conn.commit()
    conn.close()
    if updated:
        logging.info(f"Task ID {task_id} marked as done")
        print(f"Task {task_id} marked as done!")
    else:
        logging.warning(f"Attempted to complete missing Task ID {task_id}")
        print(f"Task ID {task_id} not found.")


def delete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    deleted = cursor.rowcount
    conn.commit()
    conn.close()
    if deleted:
        logging.info(f"Task ID {task_id} deleted")
        print(f"Task {task_id} deleted!")
    else:
        logging.warning(f"Attempted to delete missing Task ID {task_id}")
        print(f"Task ID {task_id} not found.")


def menu():
    while True:
        print("\n1. List Tasks | 2. Add Task | 3. Complete Task | 4. Delete Task | 5. Exit")
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            list_tasks()
        elif choice == "2":
            title = input("Enter task title: ").strip()
            if title:
                add_task(title)
        elif choice == "3":
            tid = input("Enter Task ID to complete: ").strip()
            if tid.isdigit():
                complete_task(int(tid))
        elif choice == "4":
            tid = input("Enter Task ID to delete: ").strip()
            if tid.isdigit():
                delete_task(int(tid))
        elif choice == "5":
            print("Exiting CloudOps Task Manager.")
            break
        else:
            print("Invalid choice. Try 1-5.")


if __name__ == "__main__":
    menu()
