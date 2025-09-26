from pydantic import BaseModel

# Define a Pydantic model for creating a new student
class StudentCreate(BaseModel):
    name: str
    age: int
    grade: str

# Response model can be defined similarly if needed
class StudentResponse(BaseModel):
    id: int
    name: str
    age: int
    grade: str

    class Config:
        from_attributes = True  #to work with ORM objects

# Similarly, you can define schemas for CourseData and EnrollmentData 

class CourseCreate(BaseModel):
    title: str
    description: str
    credits: int

class CourseResponse(BaseModel):
    id: int
    title: str
    description: str
    credits: int

    class Config:
        from_attributes = True  #to work with ORM objects

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int
    semester: str
    year: int

class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    semester: str
    year: int

    class Config:
        from_attributes = True  #to work with ORM objects