from sqlalchemy import Table, Column, ForeignKey, String

from app.database.base import Base


school_instructors = Table(
    "school_instructors",
    Base.metadata,
    Column("school_id", String(100), ForeignKey("schools.id"), primary_key=True),
    Column("instructor_id", String(100), ForeignKey("instructors.id"), primary_key=True),
)
