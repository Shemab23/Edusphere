from nanoid import generate
from passlib.context import CryptContext

from sqlalchemy.orm import Session
from app.services.instructor_service import InstructorService

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class InstructorController:

    @staticmethod
    def register(db: Session, data: dict):
        # 1. check if email exists
        existing = InstructorService.get_by_email(db, data["email"])
        if existing:
            raise ValueError("Instructor already exists")

        # 2. hash password
        hashed_password = pwd_context.hash(data["password"])

        # 3. create instructor
        instructor = InstructorService.create_instructor(db, {
            "id": generate(),
            "email": data["email"],
            "name": data["name"],
            "password_hash": hashed_password,
            "expertise_tags": data.get("expertise_tags", []),
            "experience_years": data.get("experience_years"),
        })

        return instructor

    @staticmethod
    def get_profile(db: Session, instructor_id: str):
        instructor = InstructorService.get_by_id(db, instructor_id)
        if not instructor:
            raise ValueError("Instructor not found")
        return instructor
