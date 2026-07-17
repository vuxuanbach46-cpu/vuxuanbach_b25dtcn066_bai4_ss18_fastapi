from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from database import Base


class Workshop(Base):
    __tablename__ = "workshops"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255))
    description = Column(String(500))
    maximum_participants = Column(Integer)
    status = Column(String(50), default="UPCOMING")
    start_time = Column(DateTime, nullable=False)

    registrations = relationship("Registration", back_populates="workshop")
