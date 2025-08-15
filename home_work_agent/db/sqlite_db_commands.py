import sqlite3
from sqlite3 import Cursor
from datetime import datetime

def __get_connection():
    return sqlite3.connect("/Users/saravanas/Projects/Coding/sqlite/student.db")

def __commit(cursor: Cursor):
    con = cursor.connection
    con.commit()
    con.close()

def insert(insert_command: str, data_to_insert: list):
    conn = __get_connection()
    conn.cursor().execute(insert_command, data_to_insert)
    conn.commit()
    conn.close()

def get(select_query: str) -> list:
    conn = __get_connection()
    rows = conn.cursor().execute(select_query).fetchall()
    conn.close()
    return rows

def main():
    print("hello I am getting exectuted")
    insert("INSERT INTO Students (name, grade, user_id, created_date) VALUES (?, ?, ?, ?)", ("saravana", "6th Grade", "s.saravana.prasad@gmail.com", datetime.now()))
    """ rows = get("select * from Students")
    for row in rows:
        print(row) """
    

if __name__ == "__main__":
    main()



