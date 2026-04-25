from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.controllers.takes_controller import TakesController

router = APIRouter(prefix="/takes", tags=["Takes"])


@router.post("/enroll")
def enroll(payload: dict, db: Session = Depends(get_db)):
    return TakesController.enroll(
        db,
        student_id=payload["student_id"],
        course_id=payload["course_id"],
    )
