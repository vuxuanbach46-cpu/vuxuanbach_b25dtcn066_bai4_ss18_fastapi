from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import schemas.student as schemas
import services.student as services
from typing import List

router = APIRouter(prefix="/students", tags=["Students"])

@router.post("/", response_model=schemas.StudentResponse)
def create_student(payload: schemas.StudentCreate, db: Session = Depends(get_db)):
    return services.create_student(db, payload)

@router.get("/", response_model=List[schemas.StudentResponse])
def get_students(db: Session = Depends(get_db)):
    return services.get_all_students(db)