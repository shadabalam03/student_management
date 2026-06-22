from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.services.admin_service import AdminService
from app.services.student_service import StudentService
from app.schemas.admin import (
    FacultyCreate,
    FacultyUpdate,
    FacultyResponse,
    TimetableCreate,
    TimetableUpdate,
    TimetableResponse,
    HolidayCreate,
    HolidayUpdate,
    HolidayResponse,
    ResultCreate,
    ResultUpdate,
    ResultResponse,
    NoticeCreate,
    NoticeUpdate,
    NoticeResponse,
)
from app.schemas.student import StudentCreate, StudentUpdate, StudentResponse
from app.utils.auth import get_current_admin

router = APIRouter(prefix="/admin", tags=["admin"])
admin_service = AdminService()
student_service = StudentService()

# Student management
@router.post("/students", response_model=StudentResponse, status_code=201)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    role = student.role.value if student.role else "student"
    return student_service.create_student(db, student, role=role)

@router.put("/students/{id}", response_model=StudentResponse)
def update_student(
    id: int,
    updates: StudentUpdate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return student_service.update_student(db, id, updates, allow_role_change=True)

@router.delete("/students/{id}", status_code=204)
def delete_student(
    id: int,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    student_service.delete_student(db, id)
    return None

# Faculty management
@router.post("/faculty", response_model=FacultyResponse, status_code=201)
def create_faculty(
    faculty: FacultyCreate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.create_faculty(db, faculty)

@router.get("/faculty", response_model=List[FacultyResponse])
def list_faculty(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.list_faculties(db, skip=skip, limit=limit)

@router.put("/faculty/{id}", response_model=FacultyResponse)
def update_faculty(
    id: int,
    updates: FacultyUpdate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.update_faculty(db, id, updates)

@router.delete("/faculty/{id}", status_code=204)
def delete_faculty(
    id: int,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    admin_service.delete_faculty(db, id)
    return None

# Timetable manage
@router.post("/timetables", response_model=TimetableResponse, status_code=201)
def create_timetable(
    timetable: TimetableCreate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.create_timetable(db, timetable)

@router.get("/timetables", response_model=List[TimetableResponse])
def list_timetables(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.list_timetables(db, skip=skip, limit=limit)

@router.put("/timetables/{id}", response_model=TimetableResponse)
def update_timetable(
    id: int,
    updates: TimetableUpdate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.update_timetable(db, id, updates)

@router.delete("/timetables/{id}", status_code=204)
def delete_timetable(
    id: int,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    admin_service.delete_timetable(db, id)
    return None

# Holiday manage
@router.post("/holidays", response_model=HolidayResponse, status_code=201)
def create_holiday(
    holiday: HolidayCreate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.create_holiday(db, holiday)

@router.get("/holidays", response_model=List[HolidayResponse])
def list_holidays(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.list_holidays(db, skip=skip, limit=limit)

@router.put("/holidays/{id}", response_model=HolidayResponse)
def update_holiday(
    id: int,
    updates: HolidayUpdate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.update_holiday(db, id, updates)

@router.delete("/holidays/{id}", status_code=204)
def delete_holiday(
    id: int,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    admin_service.delete_holiday(db, id)
    return None

# Result upload
@router.post("/results", response_model=ResultResponse, status_code=201)
def create_result(
    result: ResultCreate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.create_result(db, result)

@router.get("/results", response_model=List[ResultResponse])
def list_results(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.list_results(db, skip=skip, limit=limit)

@router.put("/results/{id}", response_model=ResultResponse)
def update_result(
    id: int,
    updates: ResultUpdate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.update_result(db, id, updates)

@router.delete("/results/{id}", status_code=204)
def delete_result(
    id: int,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    admin_service.delete_result(db, id)
    return None

# Notices add
@router.post("/notices", response_model=NoticeResponse, status_code=201)
def create_notice(
    notice: NoticeCreate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.create_notice(db, notice)

@router.get("/notices", response_model=List[NoticeResponse])
def list_notices(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.list_notices(db, skip=skip, limit=limit)

@router.put("/notices/{id}", response_model=NoticeResponse)
def update_notice(
    id: int,
    updates: NoticeUpdate,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    return admin_service.update_notice(db, id, updates)

@router.delete("/notices/{id}", status_code=204)
def delete_notice(
    id: int,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    admin_service.delete_notice(db, id)
    return None

# Enrollment manage for admin
@router.post("/enrollments", status_code=201)
def create_enrollment(
    enrollment: dict,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    from app.schemas.enrollment import EnrollmentCreate
    from app.services.enrollment_service import EnrollmentService

    enrollment_service = EnrollmentService()
    payload = EnrollmentCreate(**enrollment)
    return enrollment_service.enroll_student(db, payload)

@router.get("/enrollments")
def list_enrollments(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    from app.services.enrollment_service import EnrollmentService

    enrollment_service = EnrollmentService()
    return enrollment_service.list_enrollments(db, skip=skip, limit=limit)

@router.put("/enrollments/{id}")
def update_enrollment(
    id: int,
    updates: dict,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    from app.schemas.enrollment import EnrollmentUpdate
    from app.services.enrollment_service import EnrollmentService

    enrollment_service = EnrollmentService()
    payload = EnrollmentUpdate(**updates)
    return enrollment_service.update_grade(db, id, payload)

@router.delete("/enrollments/{id}", status_code=204)
def delete_enrollment(
    id: int,
    db: Session = Depends(get_db),
    current_admin = Depends(get_current_admin)
):
    from app.services.enrollment_service import EnrollmentService

    enrollment_service = EnrollmentService()
    enrollment_service.drop_course(db, id)
    return None
