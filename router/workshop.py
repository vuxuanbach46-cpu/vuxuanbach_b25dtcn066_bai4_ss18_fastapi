from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
import schemas.workshop as schemas
import services.workshop as services
from typing import List

router = APIRouter(prefix="/workshops", tags=["Workshops"])

@router.post("/", response_model=schemas.WorkshopResponse)
def create_workshop(payload: schemas.WorkshopCreate, db: Session = Depends(get_db)):
    return services.create_workshop(db, payload)

@router.get("/", response_model=List[schemas.WorkshopResponse])
def get_workshops(db: Session = Depends(get_db)):
    return services.get_all_workshops(db)

@router.get("/{id}", response_model=schemas.WorkshopResponse)
def get_workshop(id: int, db: Session = Depends(get_db)):
    ws = services.get_workshop_by_id(db, id)
    if not ws:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Workshop không tồn tại.")
    return ws