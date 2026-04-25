from fastapi import FastAPI

from app.database.connection import engine
from app.database.base import Base

# import routers
from app.routers.auth_router import router as auth_router
from app.routers.instructor_router import router as instructor_router
from app.routers.student_router import router as student_router
from app.routers.school_router import router as school_router
from app.routers.course_router import router as course_router
from app.routers.takes_router import router as takes_router

app = FastAPI()


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)

@app.get("/")
def health_check():
    return {
        "status": "ok",
        "message": "Edusphere backend running"
    }


# register routers
app.include_router(auth_router)
app.include_router(instructor_router)
app.include_router(student_router)
app.include_router(school_router)
app.include_router(course_router)
app.include_router(takes_router)
