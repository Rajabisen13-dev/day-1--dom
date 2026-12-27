import sqlite3

DB_NAME = "students.db"

def connect():
    return sqlite3.connect(DB_NAME)

def init_db():
    with connect() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                course TEXT NOT NULL,
                email TEXT NOT NULL
            )
        """)

def add_student(name, age, course, email):
    with connect() as connection:
        connection.execute(
            "INSERT INTO students (name, age, course, email) VALUES (?, ?, ?, ?)",
            (name, age, course, email)
        )

def get_students():
    with connect() as connection:
        return connection.execute(
            "SELECT id, name, age, course, email FROM students ORDER BY id DESC"
        ).fetchall()

def search_students(query):
    pattern = f"%{query}%"
    with connect() as connection:
        return connection.execute(
            """SELECT id, name, age, course, email FROM students
               WHERE name LIKE ? OR course LIKE ? ORDER BY id DESC""",
            (pattern, pattern)
        ).fetchall()

def update_student(student_id, name, age, course, email):
    with connect() as connection:
        connection.execute(
            """UPDATE students SET name=?, age=?, course=?, email=? WHERE id=?""",
            (name, age, course, email, student_id)
        )

def delete_student(student_id):
    with connect() as connection:
        connection.execute("DELETE FROM students WHERE id=?", (student_id,))
