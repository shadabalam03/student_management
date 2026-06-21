from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.services.student_service import StudentService
from app.utils.auth import verify_password, create_access_token
from app.utils.exceptions import UnauthorizedException
from app.schemas.student import Token

router = APIRouter(tags=["authentication"])

@router.post("/token", response_model=Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    student_service = StudentService()
    
    # Try finding student by email first
    student = student_service.repo.get_by_email(db, form_data.username)
    if not student:
        # Fallback to student_id
        student = student_service.repo.get_by_student_id(db, form_data.username)
        
    if not student or not verify_password(form_data.password, student.hashed_password):
        raise UnauthorizedException("Incorrect email/student ID or password")
        
    access_token = create_access_token(data={"sub": student.student_id})
    return {"access_token": access_token, "token_type": "bearer"}
