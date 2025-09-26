from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

#Connection String
DATABASE_URL = "postgresql://postgres:tennis123@localhost/StudentsDB"

#Create Engine
engine = create_engine(DATABASE_URL)

#Create Session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#Base class
Base = declarative_base()

#Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()