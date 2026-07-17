from schemas.student import StudentCreate
from sqlalchemy.orm import Session
from models.student import Student

def create_student_service(new_student : StudentCreate  , db : Session):
    duplicate_code = db.query(Student).filter(Student.student_code == new_student.student_code).first()
    if duplicate_code is not None : 
        return "duplicate_student_code"
    duplicate_email = db.query(Student).filter(Student.email == new_student.email).first()
    if duplicate_email is not None : 
        return "duplicate_student_email"
    
    new_data = Student(**new_student.model_dump())
    db.add(new_data)
    db.commit()
    db.refresh(new_data)
    
    return new_data