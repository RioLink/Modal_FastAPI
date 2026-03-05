from sqlalchemy import Column, Integer, ForeignKey, DateTime, String
from datetime import datetime
from db.base import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))
    resource_id = Column(Integer, ForeignKey("resources.id"))

    start_time = Column(DateTime)
    end_time = Column(DateTime)

    status = Column(String, default="pending")

    created_at = Column(DateTime, default=datetime.utcnow)