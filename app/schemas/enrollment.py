from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.schemas.student import StudentResponse
from app.schemas.course import CourseResponse

class EnrollmentCreate(BaseModel):
    student_id: int
    course_id: int

class EnrollmentUpdate(BaseModel):
    grade: Optional[str] = None

class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    enrollment_date: datetime
    grade: Optional[str] = None

    class Config:
        from_attributes = True

class EnrollmentDetailedResponse(EnrollmentResponse):
    student: StudentResponse
    course: CourseResponse

    class Config:
        from_attributes = True
