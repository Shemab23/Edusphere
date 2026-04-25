from sqlalchemy.orm import Session
from app.models.course import Course


class CourseService:

    @staticmethod
    def create(db: Session, data: dict) -> Course:
        course = Course(**data)
        db.add(course)
        db.commit()
        db.refresh(course)
        return course

    @staticmethod
    def get_by_id(db: Session, course_id: str) -> Course | None:
        return db.query(Course).filter_by(id=course_id).first()

    @staticmethod
    def list_all(db: Session, limit: int = 50):
        return db.query(Course).limit(limit).all()

    @staticmethod
    def update(db: Session, course: Course, data: dict):
        for key, value in data.items():
            setattr(course, key, value)
        db.commit()
        db.refresh(course)
        return course

    @staticmethod
    def delete(db: Session, course: Course):
        db.delete(course)
        db.commit()
