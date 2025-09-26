from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session      

from database import get_db
from models import models
from schemas import schemas

router = APIRouter()

# CRUD Operations

# Create a new student
@router.post("/students/", response_model=schemas.StudentResponse)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    db_student = models.StudentData(
        name=student.name, 
        age=student.age, 
        grade=student.grade)
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    
    return db_student

# Read all students
@router.get("/students/", response_model=list[schemas.StudentResponse])
def read_students(db: Session = Depends(get_db)):
    students = db.query(models.StudentData).all()
    return students

# Update a student
@router.put("/students/{student_id}", response_model=schemas.StudentResponse)
def update_student(student_id: int, student: schemas.StudentCreate, db: Session = Depends(get_db)):
    
    # Fetch the student to be updated
    db_student = db.query(models.StudentData).filter(models.StudentData.id == student_id).first()

    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    db_student.name = student.name  #type: ignore
    db_student.age = student.age    #type: ignore
    db_student.grade = student.grade #type: ignore
    db.commit()
    db.refresh(db_student)
    return db_student

# Delete a student
@router.delete("/students/{student_id}")   
def delete_student(student_id: int, db: Session = Depends(get_db)):
    db_student = db.query(models.StudentData).filter(models.StudentData.id == student_id).first()
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")
    db.delete(db_student)
    db.commit()
    return {"detail": "Student deleted successfully"}