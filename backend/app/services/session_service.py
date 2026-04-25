from sqlalchemy.orm import Session
from app.models.session import UserSession


class SessionService:

    @staticmethod
    def create(db: Session, data: dict) -> UserSession:
        session = UserSession(**data)
        db.add(session)
        db.commit()
        db.refresh(session)
        return session

    @staticmethod
    def get_by_token(db: Session, token: str) -> UserSession | None:
        return db.query(UserSession).filter_by(token=token).first()

    @staticmethod
    def deactivate(db: Session, session: UserSession):
        session.is_active = False
        db.commit()
