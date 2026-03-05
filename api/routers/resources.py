from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from core.deps import get_db
from services.resources import get_resources

router = APIRouter(prefix="/resources", tags=["resources"])

@router.get("/")
def list_resources(db: Session = Depends(get_db)):
    return get_resources(db)