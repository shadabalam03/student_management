from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.student import StudentCreate, StudentUpdate, StudentResponse
from app.services.student_service import StudentService
from app.utils.auth import get_current_student_id

router = APIRouter(prefix="/students", tags=["students"])
student_service = StudentService()

@router.post("/", response_model=StudentResponse, status_code=201)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    return student_service.create_student(db, student)

@router.get("/", response_model=List[StudentResponse])
def list_students(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    return student_service.list_students(db, skip=skip, limit=limit)

@router.get("/{id}", response_model=StudentResponse)
def get_student(
    id: int, 
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    return student_service.get_student(db, id)

@router.put("/{id}", response_model=StudentResponse)
def update_student(
    id: int, 
    updates: StudentUpdate, 
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    return student_service.update_student(db, id, updates)

@router.delete("/{id}", status_code=204)
def delete_student(
    id: int, 
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    student_service.delete_student(db, id)
    return None