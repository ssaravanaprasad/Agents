import sqlite3

conn = sqlite3.connect("/Users/saravanas/Projects/Coding/sqlite/student.db")
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS Students (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        grade TEXT NOT NULL,
        user_id TEXT NOT NULL,
        created_date TEXT
    )
    ''')

 