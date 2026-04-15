import sqlite3
import random

def get_random_verse():
    conn = sqlite3.connect("bible.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM verses")
    rows = cursor.fetchall()

    verse = random.choice(rows)

    conn.close()

    return f"{verse[1]} {verse[2]}:{verse[3]}\n{verse[4]}"