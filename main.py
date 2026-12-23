
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    student_id: int
    name: str
    department: str
    year: int
    email: str

students = [
    Student(
        student_id=101,
        name="Arun",
        department="CSE",
        year=3,
        email="arun@gmail.com"
    ),
        Student(
        student_id=102,
        name="varun",
        department="IT",
        year=4,
        email="varun@gmail.com"
    ),
        Student(
        student_id=103,
        name="sathish",
        department="Mech",
        year=2,
        email="sathish@gmail.com"
    ),
        Student(
        student_id=104,
        name="Atheesh",
        department="EEE",
        year=3,
        email="atheesh@gmail.com"
    )
]
@app.get("/Student")
def get_details():
    return students
@app.get("/Student/{student_id}")
def get_student(student_id: int):
    for s in students:
        if s.student_id == student_id:
            return s
    raise HTTPException(status_code=404, detail="Student not found")
@app.post("/Student")
def add_student(student: Student):
    students.append(student)
    return {"message": "Student added successfully", "student": student}
@app.put("/Student/{student_id}")
def update_student(student_id: int, student: Student):
    for i, s in enumerate(students):
        if s.student_id == student_id:
            students[i] = student
            return {"message": "Student updated successfully"}
    raise HTTPException(status_code=404, detail="Student not found")
@app.delete("/Student/{student_id}")
def delete_student(student_id: int):
    for s in students:
        if s.student_id == student_id:
            students.remove(s)
            return {"message": "Student deleted successfully"}
    raise HTTPException(status_code=404, detail="Student not found")

