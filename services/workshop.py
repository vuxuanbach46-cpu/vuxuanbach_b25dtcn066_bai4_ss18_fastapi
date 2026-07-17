from sqlalchemy.orm import Session
from models.workshop import Workshop
from schemas.workshop import WorkshopCreate

def create_workshop(db: Session, workshop_data: WorkshopCreate):
    new_workshop = Workshop(**workshop_data.model_dump())
    db.add(new_workshop)
    db.commit()
    db.refresh(new_workshop)
    return new_workshop

def get_all_workshops(db: Session):
    return db.query(Workshop).all()

def get_workshop_by_id(db: Session, workshop_id: int):
    return db.query(Workshop).filter(Workshop.id == workshop_id).first()