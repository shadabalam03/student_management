from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.student import StudentCreate, StudentUpdate, StudentResponse, UserRole
from app.services.student_service import StudentService
from app.utils.auth import get_current_admin, get_current_student, get_current_user, get_current_user_optional
from app.utils.exceptions import ForbiddenException

router = APIRouter(prefix="/students", tags=["students"])
student_service = StudentService()

@router.post("/", response_model=StudentResponse, status_code=201)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    return student_service.create_student(db, student, role=UserRole.student.value)

@router.post("/admin", response_model=StudentResponse, status_code=201)
def create_admin_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user_optional)
):
    if current_user:
        if current_user.role != UserRole.admin.value:
            raise ForbiddenException("Admin role required")
    else:
        if student.role != UserRole.admin:
            raise ForbiddenException("Initial admin creation must specify admin role")
        if student_service.count_students(db) > 0:
            raise ForbiddenException("Admin creation requires an existing admin")

    return student_service.create_student(db, student, role=student.role.value)

@router.get("/", response_model=List[StudentResponse])
def list_students(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return student_service.list_students(db, skip=skip, limit=limit)

@router.get("/me", response_model=StudentResponse)
def get_my_profile(
    current_student = Depends(get_current_student)
):
    return current_student

@router.put("/me", response_model=StudentResponse)
def update_my_profile(
    updates: StudentUpdate,
    db: Session = Depends(get_db),
    current_student = Depends(get_current_student)
):
    if updates.role is not None:
        raise ForbiddenException("Students cannot change their own role")
    return student_service.update_student(db, current_student.id, updates)

@router.get("/{id}", response_model=StudentResponse)
def get_student(
    id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.role != UserRole.admin.value and current_user.id != id:
        raise ForbiddenException("Cannot access another student's record")
    return student_service.get_student(db, id)

@router.put("/{id}", response_model=StudentResponse)
def update_student(
    id: int,
    updates: StudentUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.role != UserRole.admin.value and current_user.id != id:
        raise ForbiddenException("Cannot update another student's record")
    if current_user.role != UserRole.admin.value and updates.role is not None:
        raise ForbiddenException("Cannot change role")
    return student_service.update_student(db, id, updates, allow_role_change=True)

@router.delete("/{id}", status_code=204)
def delete_student(
    id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    if current_user.role != UserRole.admin.value and current_user.id != id:
        raise ForbiddenException("Cannot delete another student's record")
    student_service.delete_student(db, id)
    return None
