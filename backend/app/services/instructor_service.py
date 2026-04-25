from sqlalchemy.orm import Session
from app.models.instructor import Instructor


class InstructorService:

    @staticmethod
    def create(db: Session, data: dict) -> Instructor:
        instructor = Instructor(**data)
        db.add(instructor)
        db.commit()
        db.refresh(instructor)
        return instructor

    @staticmethod
    def get_by_id(db: Session, instructor_id: str) -> Instructor | None:
        return db.query(Instructor).filter_by(id=instructor_id).first()

    @staticmethod
    def get_by_email(db: Session, email: str) -> Instructor | None:
        return db.query(Instructor).filter_by(email=email).first()

    @staticmethod
    def list_all(db: Session, limit: int = 50):
        return db.query(Instructor).limit(limit).all()

    @staticmethod
    def update(db: Session, instructor: Instructor, data: dict):
        for key, value in data.items():
            setattr(instructor, key, value)
        db.commit()
        db.refresh(instructor)
        return instructor

    @staticmethod
    def delete(db: Session, instructor: Instructor):
        db.delete(instructor)
        db.commit()
