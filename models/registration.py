from sqlalchemy import Column, Integer, ForeignKey, DateTime, String
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class Registration(Base):
    __tablename__ = "registrations"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id", ondelete="CASCADE"))
    workshop_id = Column(Integer, ForeignKey("workshops.id", ondelete="CASCADE"))
    registered_at = Column(DateTime, default=datetime.now)
    status = Column(String(50), default="CONFIRMED")

    student = relationship("Student", back_populates="registrations")
    workshop = relationship("Workshop", back_populates="registrations")
