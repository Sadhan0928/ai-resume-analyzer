import sqlite3


def initialize_database():

    connection = sqlite3.connect("resume_history.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS analysis_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            filename TEXT,
            ats_score INTEGER,
            match_score INTEGER,
            analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_analysis(
    user_id,
    filename,
    ats_score,
    match_score
):

    connection = sqlite3.connect("resume_history.db")

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO analysis_history(
            user_id,
            filename,
            ats_score,
            match_score
        )
        VALUES (?, ?, ?, ?)
    """, (
        user_id,
        filename,
        ats_score,
        match_score
    ))

    connection.commit()
    connection.close()


def get_analysis_history(user_id):

    connection = sqlite3.connect("resume_history.db")

    cursor = connection.cursor()

    cursor.execute("""
        SELECT filename,
               ats_score,
               match_score,
               analysis_date
        FROM analysis_history
        WHERE user_id = ?
        ORDER BY analysis_date DESC
    """, (user_id,))

    data = cursor.fetchall()

    connection.close()

    return data