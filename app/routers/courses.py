from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.schemas.course import CourseCreate, CourseUpdate, CourseResponse
from app.services.course_service import CourseService
from app.utils.auth import get_current_user, get_current_admin
from app.models.student import Student

router = APIRouter(prefix="/courses", tags=["courses"])
course_service = CourseService()

@router.post("/", response_model=CourseResponse, status_code=201)
def create_course(
    course: CourseCreate,
    db: Session = Depends(get_db),
    current_admin: Student = Depends(get_current_admin)
):
    return course_service.create_course(db, course)

@router.get("/", response_model=List[CourseResponse])
def list_courses(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: Student = Depends(get_current_user)
):
    return course_service.list_courses(db, skip=skip, limit=limit)

@router.get("/{id}", response_model=CourseResponse)
def get_course(
    id: int,
    db: Session = Depends(get_db),
    current_user: Student = Depends(get_current_user)
):
    return course_service.get_course(db, id)

@router.put("/{id}", response_model=CourseResponse)
def update_course(
    id: int,
    updates: CourseUpdate,
    db: Session = Depends(get_db),
    current_admin: Student = Depends(get_current_admin)
):
    return course_service.update_course(db, id, updates)

@router.delete("/{id}", status_code=204)
def delete_course(
    id: int,
    db: Session = Depends(get_db),
    current_admin: Student = Depends(get_current_admin)
):
    course_service.delete_course(db, id)
    return None
