from sqlalchemy.orm import Session
from app.models.school import School


class SchoolService:

    @staticmethod
    def create(db: Session, data: dict) -> School:
        school = School(**data)
        db.add(school)
        db.commit()
        db.refresh(school)
        return school

    @staticmethod
    def get_by_id(db: Session, school_id: str) -> School | None:
        return db.query(School).filter_by(id=school_id).first()

    @staticmethod
    def list_all(db: Session, limit: int = 50):
        return db.query(School).limit(limit).all()

    @staticmethod
    def update(db: Session, school: School, data: dict):
        for key, value in data.items():
            setattr(school, key, value)
        db.commit()
        db.refresh(school)
        return school

    @staticmethod
    def delete(db: Session, school: School):
        db.delete(school)
        db.commit()
