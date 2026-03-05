from sqlalchemy.orm import Session
from db.models.resource import Resource

def create_resource(db: Session, data):
    resource = Resource(**data.dict())

    db.add(resource)
    db.commit()
    db.refresh(resource)

    return resource

def get_resources(db: Session):
    return db.query(Resource).all()