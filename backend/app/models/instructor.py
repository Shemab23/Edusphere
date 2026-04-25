from typing import List, Optional

from sqlalchemy import String, Integer, Boolean, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.associations import school_instructors



class Instructor(Base):
    __tablename__ = "instructors"

    id: Mapped[str] = mapped_column(String(100), primary_key=True)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)

    expertise_tags: Mapped[List[str]] = mapped_column(JSON, default=list)
    experience_years: Mapped[Optional[int]] = mapped_column(Integer)
    is_active: Mapped[bool] = mapped_column(Boolean, default=False)

    schools: Mapped[List["School"]] = relationship(
        "School",
        secondary=school_instructors,
        back_populates="instructors",
    )

    courses: Mapped[List["Course"]] = relationship(
        "Course",
        back_populates="instructor",
    )

    @property
    def role(self) -> str:
        return "instructor"
