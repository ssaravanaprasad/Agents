from . import sqlite_db_commands
from datetime import datetime

class Student:
    def __init__(self, id: str, name: str, grade: str, user_id: str, created_date: datetime):
        self.id = id
        self.name = name
        self.grade = grade
        self.user_id = user_id
        self.created_date = created_date
    

def add_student(name: str, grade: str, user_id: str) -> Student:
    sqlite_db_commands.insert("INSERT INTO Students (name, grade, user_id, created_date) VALUES (?, ?, ?, ?)",
                            (name, grade, user_id, datetime.now()))
    return get_student(user_id)


def get_student(user_id: str) -> Student:
    rows = sqlite_db_commands.get("select * from Students where user_id = '" + user_id + "'")
    if not rows:
        return None
    else:
        return Student(rows[0][0], rows[0][1], rows[0][2], rows[0][3], rows[0][4]) 


def main():
    print(get_student("s.saravana.prasad@gmail.com"))

    """print(add_student("saravana", "5th grade", "sap").id)
    print(add_student("shaunak",  "3rd grade", "shaun").id)
    print(add_student("sanjana",  "8th grade", "sanju").id)"""
    

if __name__ == "__main__":
    main()
