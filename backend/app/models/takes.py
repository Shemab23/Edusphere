from sqlalchemy import String, ForeignKey, Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Takes(Base):
    __tablename__ = "takes"

    id: Mapped[str] = mapped_column(String(100), primary_key=True)

    student_id: Mapped[str] = mapped_column(
        String(100),
        ForeignKey("students.id"),
        nullable=False
    )

    course_id: Mapped[str] = mapped_column(
        String(100),
        ForeignKey("courses.id"),
        nullable=False
    )

    progress: Mapped[int] = mapped_column(Integer, default=0)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)

    student = relationship("Student", back_populates="takes")
    course = relationship("Course")
