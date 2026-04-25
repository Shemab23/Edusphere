from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.controllers.student_controller import StudentController

router = APIRouter(prefix="/students", tags=["Students"])


@router.get("/{student_id}")
def get_student(student_id: str, db: Session = Depends(get_db)):
    try:
        student = StudentController.get_profile(db, student_id)
        return student
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
