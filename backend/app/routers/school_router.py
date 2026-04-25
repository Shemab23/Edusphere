from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.controllers.school_controller import SchoolController

router = APIRouter(prefix="/schools", tags=["Schools"])


@router.post("/")
def create_school(payload: dict, db: Session = Depends(get_db)):
    return SchoolController.create(db, payload)


@router.get("/")
def list_schools(db: Session = Depends(get_db)):
    return SchoolController.list(db)
