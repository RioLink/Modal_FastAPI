from sqlalchemy.orm import Session
from db.models.booking import Booking

def check_availability(db: Session, resource_id, start, end):
    conflict = db.query(Booking).filter(
        Booking.resource_id == resource_id,
        Booking.start_time < end,
        Booking.end_time > start,
        Booking.status.in_(["pending","approved"])
    ).first()

    return conflict is None