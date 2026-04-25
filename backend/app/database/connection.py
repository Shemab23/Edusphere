from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database.base import Base
from app.core.config import settings

# conection URL
DATABASE_URL = (
    f"postgresql+psycopg2://{settings.DB_USER}:"
    f"{settings.DB_PASSWORD}@{settings.DB_HOST}:"
    f"{settings.DB_PORT}/{settings.DB_NAME}"
)

#Engine
engine = create_engine(
    DATABASE_URL,
    echo=True,  # shows sql logs (good for debugging)
)


# Session  (what you use in services)
SessionLoval = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Dependency-style session (we'll use later in FastAPI)
def get_db():
    db = SessionLoval()
    try:
        yield db
    finally:
        db.close()
