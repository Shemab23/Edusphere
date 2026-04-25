from sqlalchemy.orm import Session
from app.models.takes import Takes


class TakesService:

    @staticmethod
    def create(db: Session, data: dict) -> Takes:
        takes = Takes(**data)
        db.add(takes)
        db.commit()
        db.refresh(takes)
        return takes

    @staticmethod
    def get_by_id(db: Session, takes_id: str) -> Takes | None:
        return db.query(Takes).filter_by(id=takes_id).first()

    @staticmethod
    def list_all(db: Session, limit: int = 50):
        return db.query(Takes).limit(limit).all()

    @staticmethod
    def update(db: Session, takes: Takes, data: dict):
        for key, value in data.items():
            setattr(takes, key, value)
        db.commit()
        db.refresh(takes)
        return takes

    @staticmethod
    def delete(db: Session, takes: Takes):
        db.delete(takes)
        db.commit()
