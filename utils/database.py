import sqlite3

DB_NAME = "cabaicare.db"

def create_table():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        disease TEXT,
        confidence REAL,
        detection_time TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_detection(disease, confidence, detection_time):
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO history
    (disease, confidence, detection_time)
    VALUES (?, ?, ?)
    """, (
        disease,
        confidence,
        detection_time
    ))

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT *
    FROM history
    ORDER BY id DESC
    """)

    data = cursor.fetchall()

    conn.close()

    return data
def get_statistics():
    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute("""
    SELECT disease, COUNT(*)
    FROM history
    GROUP BY disease
    """)

    data = cursor.fetchall()

    conn.close()

    return data

def clear_history():

    conn = sqlite3.connect(DB_NAME)

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM history"
    )

    conn.commit()

    conn.close()