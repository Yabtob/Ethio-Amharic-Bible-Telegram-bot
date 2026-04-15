import sqlite3

def search_verse(word):

    conn = sqlite3.connect("bible.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT book,chapter,verse,text FROM verses WHERE text LIKE ?",
        ('%' + word + '%',)
    )

    results = cursor.fetchall()

    conn.close()

    if not results:
        return "No verse found."

    output = ""
    for r in results[:5]:
        output += f"{r[0]} {r[1]}:{r[2]}\n{r[3]}\n\n"

    return output