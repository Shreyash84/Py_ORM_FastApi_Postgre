from fastapi import FastAPI
from database import engine, Base

from routes import studentRoutes, courseRoutes, enrollmentRoute

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(studentRoutes.router)
app.include_router(courseRoutes.router)
app.include_router(enrollmentRoute.router)


@app.get("/")
def read_root():
    return {"message": "Welcome to the Student Course Enrollment API"}

#Dependency to get DB session

  

