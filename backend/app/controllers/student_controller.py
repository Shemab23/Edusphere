from nanoid import generate
from passlib.context import CryptContext

from sqlalchemy.orm import Session
from app.services.student_service import StudentService

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class StudentController:

    @staticmethod
    def register(db: Session, data: dict):
        existing = StudentService.get_by_email(db, data["email"])
        if existing:
            raise ValueError("Student already exists")

        hashed_password = pwd_context.hash(data["password"])

        student = StudentService.create_student(db, {
            "id": generate(),
            "email": data["email"],
            "name": data.get("name"),
            "password_hash": hashed_password,
            "location_metadata": data.get("location_metadata"),
        })

        return student

    @staticmethod
    def get_profile(db: Session, student_id: str):
        student = StudentService.get_by_id(db, student_id)
        if not student:
            raise ValueError("Student not found")
        return student
