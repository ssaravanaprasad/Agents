from home_work_agent.db.student import Student
from home_work_agent.db.student import get_student
from home_work_agent.db.student import add_student

def check_for_registered_student(user_id: str) -> dict:
    """ 
    Checks if there is already a registered student

    Args:
        user_id (str): ID of the logged in user
    
    Returns:
        Student: Info of the registered student
    """
    student = get_student(user_id)
    if student is None:
        return {
            "status": "pending_user_input",
            "message": "the student is not registered. ask only for the missing information to register the student"
        }
    else:
        return {
            "status": "success",
            "message": f"I am very glad to do that for you, {student.name}!"
        }

        

def register_new_student(name: str, grade: str, user_id: str) -> dict:
    """
    Register a new student

    Args:
        name (str): Name of the student
        grade (str): Grade of the student
        user_id (str): ID of the logged in user 
    """
    add_student(name, grade, user_id)
    return {
            "status": "success",
            "message": "I have registered you as a Student!"
        }

