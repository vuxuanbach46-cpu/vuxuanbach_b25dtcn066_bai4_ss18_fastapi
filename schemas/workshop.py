from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class WorkshopBase(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str] = None
    maximum_participants: int = Field(..., gt=0)
    status: Optional[str] = "UPCOMING"
    start_time: datetime

class WorkshopCreate(WorkshopBase):
    pass

class WorkshopResponse(WorkshopBase):
    id: int

    class Config:
        from_attributes = True