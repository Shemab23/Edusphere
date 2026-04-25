from nanoid import generate
from sqlalchemy.orm import Session
from app.services.school_service import SchoolService


class SchoolController:

    @staticmethod
    def create(db: Session, data: dict):
        school = SchoolService.create_school(db, {
            "id": generate(),
            "name": data["name"],
            "description": data.get("description"),
            "is_active": True,
        })
        return school

    @staticmethod
    def list(db: Session):
        return SchoolService.list_all(db)
