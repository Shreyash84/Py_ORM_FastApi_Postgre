from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session      
from database import get_db
from schemas import schemas
from models import models

router = APIRouter()

#CourseRoutes
@router.post("/courses/", response_model=schemas.CourseResponse)
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    db_course = models.CourseData(
        title=course.title,
        description=course.description,
        credits=course.credits
    )
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course

@router.get("/courses/{course_id}", response_model=schemas.CourseResponse)
def read_course(course_id:int, db: Session = Depends(get_db)):
    db_course = db.query(models.CourseData).filter(models.CourseData.id == course_id).first()
    if db_course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return db_course

@router.get("/courses/{course_id}/students", response_model=list[schemas.StudentResponse])
def get_students_in_course(course_id: int, db: Session = Depends(get_db)):
    db_course = db.query(models.CourseData).filter(models.CourseData.id == course_id).first()
    if db_course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return [enrollment.student for enrollment in db_course.enrollments]


