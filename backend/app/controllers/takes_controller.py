from nanoid import generate
from sqlalchemy.orm import Session
from app.services.takes_service import TakesService


class TakesController:

    @staticmethod
    def enroll(db: Session, student_id: str, course_id: str):
        return TakesService.enroll(db, {
            "id": generate(),
            "student_id": student_id,
            "course_id": course_id,
        })
