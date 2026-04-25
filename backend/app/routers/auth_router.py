from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.controllers.instructor_controller import InstructorController
from app.controllers.student_controller import StudentController
from app.controllers.session_controller import SessionController

router = APIRouter(prefix="/auth", tags=["Auth"])



@router.post("/register/instructor")
def register_instructor(payload: dict, request: Request, db: Session = Depends(get_db)):
    try:
        instructor = InstructorController.register(db, payload)

        session = SessionController.create_session(
            db,
            user_id=instructor.id,
            ip=request.client.host
        )

        return {
            "user": {
                "id": instructor.id,
                "email": instructor.email,
                "role": "instructor"
            },
            "token": session.token
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/register/student")
def register_student(payload: dict, request: Request, db: Session = Depends(get_db)):
    try:
        student = StudentController.register(db, payload)

        session = SessionController.create_session(
            db,
            user_id=student.id,
            ip=request.client.host
        )

        return {
            "user": {
                "id": student.id,
                "email": student.email,
                "role": "student"
            },
            "token": session.token
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
