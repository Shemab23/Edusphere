from typing import Optional, List

from sqlalchemy import String, Boolean, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base



class Student(Base):
    __tablename__ = "students"

    id: Mapped[str] = mapped_column(String(100), primary_key=True)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    name: Mapped[Optional[str]] = mapped_column(String(100))
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    location_metadata: Mapped[Optional[dict]] = mapped_column(JSON)
    graduated: Mapped[bool] = mapped_column(Boolean, default=False)

    takes: Mapped[List["Takes"]] = relationship(
        back_populates="student",
    )

    @property
    def role(self) -> str:
        return "student"
