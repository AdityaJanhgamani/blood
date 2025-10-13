import sqlite3

def init_db():
    conn = sqlite3.connect('blood.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS donors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            blood TEXT NOT NULL,
            phone TEXT NOT NULL,
            location TEXT NOT NULL
        )
    ''')
    conn.close()

# Call this once when the app starts
init_db()
