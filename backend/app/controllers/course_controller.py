from nanoid import generate
from sqlalchemy.orm import Session
from app.services.course_service import CourseService


class CourseController:

    @staticmethod
    def create(db: Session, data: dict):
        course = CourseService.create_course(db, {
            "id": generate(),
            "title": data["title"],
            "description": data.get("description"),
            "instructor_id": data["instructor_id"],
            "school_id": data["school_id"],
            "is_published": False,
        })
        return course

    @staticmethod
    def list(db: Session):
        return CourseService.list_all(db)
