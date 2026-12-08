from fastapi import FastAPI  # pip install fastapi uvicorn
app = FastAPI()

# Student dataset
students = [
    {"id": 1, "name": "Rahul", "course": "Python", "marks": 85},
    {"id": 2, "name": "Priya", "course": "Data Science", "marks": 90},
    {"id": 3, "name": "Amit", "course": "Machine Learning", "marks": 78}
]

# 1. GET - Display all students
@app.get("/students")
def get_students():
    return students

# 2. GET - Search student by ID
@app.get("/students/{id}")
def get_student(id: int):
    for student in students:
        if student["id"] == id:
            return student
    return {"message": "Student not found"}

# 3. POST - Add new student
@app.post("/students")
def add_student(name: str, course: str, marks: int):
    new_student = {
        "id": len(students) + 1,
        "name": name,
        "course": course,
        "marks": marks
    }
    students.append(new_student)
    return {
        "message": "Student added successfully",
        "data": new_student
    }

# 4. PUT - Update student
@app.put("/students/{id}")
def update_student(id: int, name: str, course: str, marks: int):
    for student in students:
        if student["id"] == id:
            student["name"] = name
            student["course"] = course
            student["marks"] = marks
            return {
                "message": "Student updated successfully",
                "data": student
            }
    return {"message": "Student not found"}

# 5. DELETE - Delete student
@app.delete("/students/{id}")
def delete_student(id: int):
    for student in students:
        if student["id"] == id:
            students.remove(student)
            return {"message": "Student deleted successfully"}
    return {"message": "Student not found"}
