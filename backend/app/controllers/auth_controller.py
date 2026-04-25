from sqlalchemy.orm import Session

from passlib.context import CryptContext

from app.services.instructor_service import InstructorService
from app.models.instructor import Instructor


# password hashing utility
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class AuthController:

    @staticmethod
    def register_instructor(db: Session, data: dict) -> Instructor:
        # 1. check if exists
        existing = InstructorService.get_by_email(db, data["email"])
        if existing:
            raise ValueError("Instructor already exists")

        # 2. hash password
        hashed_password = pwd_context.hash(data["password"])

        # 3. prepare instructor payload
        instructor_data = {
            "id": data["id"],
            "email": data["email"],
            "name": data["name"],
            "password_hash": hashed_password,
            "expertise_tags": data.get("expertise_tags", []),
            "experience_years": data.get("experience_years"),
            "is_active": True,
        }

        # 4. create via service
        return InstructorService.create_instructor(db, instructor_data)
