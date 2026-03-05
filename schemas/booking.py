from pydantic import BaseModel
from datetime import datetime

class BookingCreate(BaseModel):
    resource_id: int
    start_time: datetime
    end_time: datetime

class BookingOut(BaseModel):
    id: int
    resource_id: int
    start_time: datetime
    end_time: datetime
    status: str

    class Config:
        orm_mode = True