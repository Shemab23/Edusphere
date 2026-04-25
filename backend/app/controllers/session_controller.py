from datetime import datetime, timedelta, timezone
from nanoid import generate

from sqlalchemy.orm import Session
from app.services.session_service import SessionService


class SessionController:

    @staticmethod
    def create_session(db: Session, user_id: str, ip: str):
        token = generate()

        session = SessionService.create_session(db, {
            "id": generate(),
            "user_id": user_id,
            "token": token,
            "expires_at": datetime.now(timezone.utc) + timedelta(days=7),
            "ip_address": ip,
        })

        return session

    @staticmethod
    def validate_session(db: Session, token: str):
        session = SessionService.get_by_token(db, token)

        if not session:
            return None

        if not session.is_active:
            return None

        if session.expires_at < datetime.now(timezone.utc):
            return None

        return session
