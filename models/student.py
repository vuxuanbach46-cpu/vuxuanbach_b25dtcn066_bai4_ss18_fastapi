from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base



class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True , autoincrement=True)
    student_code = Column(String(50), unique=True, index=True)
    full_name = Column(String(255))
    email = Column(String(255), unique=True)
    status = Column(String(50), default="ACTIVE")

    registrations = relationship("Registration", back_populates="student")
