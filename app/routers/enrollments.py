from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.enrollment import EnrollmentCreate, EnrollmentUpdate, EnrollmentResponse, EnrollmentDetailedResponse
from app.services.enrollment_service import EnrollmentService
from app.utils.auth import get_current_student_id

router = APIRouter(prefix="/enrollments", tags=["enrollments"])
enrollment_service = EnrollmentService()

@router.post("/", response_model=EnrollmentResponse, status_code=201)
def enroll_student(
    enrollment: EnrollmentCreate, 
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    return enrollment_service.enroll_student(db, enrollment)

@router.get("/", response_model=List[EnrollmentDetailedResponse])
def list_enrollments(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    return enrollment_service.list_enrollments(db, skip=skip, limit=limit)

@router.get("/{id}", response_model=EnrollmentDetailedResponse)
def get_enrollment(
    id: int, 
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    return enrollment_service.get_enrollment(db, id)

@router.get("/student/{student_id}", response_model=List[EnrollmentDetailedResponse])
def list_by_student(
    student_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    return enrollment_service.list_by_student(db, student_id, skip, limit)

@router.get("/course/{course_id}", response_model=List[EnrollmentDetailedResponse])
def list_by_course(
    course_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    return enrollment_service.list_by_course(db, course_id, skip, limit)

@router.put("/{id}", response_model=EnrollmentResponse)
def update_grade(
    id: int, 
    updates: EnrollmentUpdate, 
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    return enrollment_service.update_grade(db, id, updates)

@router.delete("/{id}", status_code=204)
def drop_course(
    id: int, 
    db: Session = Depends(get_db),
    current_student: str = Depends(get_current_student_id)
):
    enrollment_service.drop_course(db, id)
    return None
