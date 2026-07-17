from pydantic import BaseModel
from datetime import datetime
from typing import List
from schemas.student import StudentResponse
from schemas.workshop import WorkshopResponse

class RegistrationCreate(BaseModel):
    student_id: int
    workshop_id: int

class RegistrationResponse(BaseModel):
    id: int
    student_id: int
    workshop_id: int
    registered_at: datetime
    status: str

    class Config:
        from_attributes = True

# Các schema cho dữ liệu lồng nhau hai chiều
class StudentWorkshopsResponse(BaseModel):
    student_id: int
    full_name: str
    workshops: List[WorkshopResponse]

    class Config:
        from_attributes = True

class WorkshopStudentsResponse(BaseModel):
    workshop_id: int
    title: str
    students: List[StudentResponse]

    class Config:
        from_attributes = True