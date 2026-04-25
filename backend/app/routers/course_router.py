from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.controllers.course_controller import CourseController

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("/")
def create_course(payload: dict, db: Session = Depends(get_db)):
    return CourseController.create(db, payload)


@router.get("/")
def list_courses(db: Session = Depends(get_db)):
    return CourseController.list(db)
