from sqlalchemy.orm import Session
from app.models.student import Student


class StudentService:

    @staticmethod
    def create(db: Session, data: dict) -> Student:
        student = Student(**data)
        db.add(student)
        db.commit()
        db.refresh(student)
        return student

    @staticmethod
    def get_by_id(db: Session, student_id: str) -> Student | None:
        return db.query(Student).filter_by(id=student_id).first()

    @staticmethod
    def get_by_email(db: Session, email: str) -> Student | None:
        return db.query(Student).filter_by(email=email).first()

    @staticmethod
    def list_all(db: Session, limit: int = 50):
        return db.query(Student).limit(limit).all()

    @staticmethod
    def update(db: Session, student: Student, data: dict):
        for key, value in data.items():
            setattr(student, key, value)
        db.commit()
        db.refresh(student)
        return student

    @staticmethod
    def delete(db: Session, student: Student):
        db.delete(student)
        db.commit()
