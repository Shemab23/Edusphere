from typing import List, Optional

from sqlalchemy import String, Text, Integer, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.associations import school_instructors



class School(Base):
    __tablename__ = "schools"

    id: Mapped[str] = mapped_column(String(100), primary_key=True)

    name: Mapped[str] = mapped_column(String(150), nullable=False, unique=True)
    country: Mapped[Optional[str]] = mapped_column(String(100))
    language: Mapped[Optional[str]] = mapped_column(String(50))

    description: Mapped[Optional[str]] = mapped_column(Text)

    # simple ranking field (we evolve later into proper ranking system)
    ranking_score: Mapped[int] = mapped_column(Integer, default=0)

    # flexible configuration (templates, rules, UI preferences)
    config: Mapped[Optional[dict]] = mapped_column(JSON)

    # Relationships
    instructors: Mapped[List["Instructor"]] = relationship(
        secondary=school_instructors,
        back_populates="schools",
    )
