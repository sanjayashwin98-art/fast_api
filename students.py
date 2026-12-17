from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# Student details
class Student(BaseModel):
    name: str
    age: int
    department: str

# Get student details
@router.get("/students")
def get_students():

    return {
        "name": "Sanjay",
        "age": 20,
        "department": "AI&DS"
    }


# Add new student
@router.post("/students")
def add_student(student: Student):

    return {
        "message": "Student added successfully",
        "student": student
    }