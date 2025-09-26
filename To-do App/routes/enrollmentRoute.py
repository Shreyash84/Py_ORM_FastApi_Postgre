from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas import schemas
from models import models

router = APIRouter()

# EnrollmentRoutes

@router.post("/enrollments/", response_model=schemas.EnrollmentResponse)
def create_enrollment(enrollment: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    student = db.query(models.StudentData).filter(models.StudentData.id == enrollment.student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    course = db.query(models.CourseData).filter(models.CourseData.id == enrollment.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    db_enrollment = models.EnrollmentData(
        student_id=enrollment.student_id,
        course_id=enrollment.course_id,
        semester=enrollment.semester,
        year=enrollment.year
    )
    db.add(db_enrollment)
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment

# Read Enrollments

@router.get("/enrollments/", response_model=list[schemas.EnrollmentResponse])
def read_enrollments(db: Session = Depends(get_db)):
    enrollments = db.query(models.EnrollmentData).all()
    return enrollments
