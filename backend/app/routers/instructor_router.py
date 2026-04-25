from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.controllers.instructor_controller import InstructorController

router = APIRouter(prefix="/instructors", tags=["Instructors"])


@router.get("/{instructor_id}")
def get_instructor(instructor_id: str, db: Session = Depends(get_db)):
    try:
        instructor = InstructorController.get_profile(db, instructor_id)
        return instructor
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
