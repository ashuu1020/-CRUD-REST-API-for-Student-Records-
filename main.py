
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Student CRUD API")


class Student(BaseModel):
    name: str
    age: int
    course: str


students = {
    1: {"name": "Riya", "age": 21, "course": "MCA"},
    2: {"name": "Aman", "age": 22, "course": "MCA"}
}


@app.post("/students")
def create_student(student: Student):
    new_id = max(students.keys(), default=0) + 1

    students[new_id] = student.model_dump()

    return {
        "message": "Student created",
        "id": new_id,
        "data": students[new_id]
    }


@app.get("/students")
def get_students():
    return students


@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "id": student_id,
        "data": students[student_id]
    }


@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student updated",
        "id": student_id,
        "data": students[student_id]
    }


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    deleted_student = students.pop(student_id)

    return {
        "message": "Student deleted",
        "data": deleted_student
    }
