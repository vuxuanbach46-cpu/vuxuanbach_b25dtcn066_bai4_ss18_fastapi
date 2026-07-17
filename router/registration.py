from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
import schemas.registration as schemas
import services.registration as services

router = APIRouter(tags=["Registrations"])

@router.post("/registrations", response_model=schemas.RegistrationResponse, status_code=status.HTTP_201_CREATED)
def create_registration(payload: schemas.RegistrationCreate, db: Session = Depends(get_db)):
    return services.enroll_workshop(db, payload)

@router.put("/registrations/{id}", response_model=schemas.RegistrationResponse)
def cancel_registration(id: int, db: Session = Depends(get_db)):
    return services.cancel_registration(db, id)

@router.get("/students/{id}/workshops", response_model=schemas.StudentWorkshopsResponse)
def get_student_workshops(id: int, db: Session = Depends(get_db)):
    return services.get_student_workshops_list(db, id)

@router.get("/workshops/{id}/students", response_model=schemas.WorkshopStudentsResponse)
def get_workshop_students(id: int, db: Session = Depends(get_db)):
    return services.get_workshop_students_list(db, id)