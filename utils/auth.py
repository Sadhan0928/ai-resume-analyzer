import sqlite3
from werkzeug.security import generate_password_hash
from werkzeug.security import check_password_hash


def initialize_users_table():

    connection = sqlite3.connect("resume_history.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def register_user(name, email, password):

    connection = sqlite3.connect("resume_history.db")

    cursor = connection.cursor()

    hashed_password = generate_password_hash(password)

    try:
        cursor.execute("""
            INSERT INTO users(name,email,password)
            VALUES(?,?,?)
        """, (
            name,
            email,
            hashed_password
        ))

        connection.commit()

        return True

    except:
        return False

    finally:
        connection.close()


def login_user(email, password):

    connection = sqlite3.connect("resume_history.db")

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id,name,password
        FROM users
        WHERE email=?
    """, (email,))

    user = cursor.fetchone()

    connection.close()

    if user and check_password_hash(
        user[2],
        password
    ):
        return user

    return None