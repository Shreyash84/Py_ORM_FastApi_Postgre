from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class StudentData(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True) #auto-incrementing primary key
    name = Column(String, index=True)  #indexed column
    age = Column(Integer)
    grade = Column(String)

    # Relationships with EnrollmentData 
    enrollments = relationship("EnrollmentData", back_populates="student")

class CourseData(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True) #auto-incrementing primary key
    title = Column(String, index=True)  #indexed column
    description = Column(String)
    credits = Column(Integer)

    # Relationships with EnrollmentData
    enrollments = relationship("EnrollmentData", back_populates="course")

class EnrollmentData(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True) #auto-incrementing primary key
    student_id = Column(Integer, ForeignKey("students.id"), index=True)  #indexed column
    course_id = Column(Integer, ForeignKey("courses.id"), index=True)   #indexed column
    semester = Column(String)
    year = Column(Integer)

    # Foreign Key Relationships
    student = relationship("StudentData", back_populates="enrollments")
    course = relationship("CourseData", back_populates="enrollments")