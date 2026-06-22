from datetime import date
from pydantic import BaseModel
from typing import Optional

class FacultyBase(BaseModel):
    faculty_name: str
    faculty_id: str
    email: str
    department: Optional[str] = None
    designation: Optional[str] = None

class FacultyCreate(FacultyBase):
    pass

class FacultyUpdate(BaseModel):
    faculty_name: Optional[str] = None
    email: Optional[str] = None
    department: Optional[str] = None
    designation: Optional[str] = None

class FacultyResponse(FacultyBase):
    id: int

    class Config:
        from_attributes = True

class TimetableBase(BaseModel):
    title: str
    course_id: Optional[int] = None
    faculty_id: Optional[int] = None
    day_of_week: Optional[str] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    location: Optional[str] = None
    notes: Optional[str] = None

class TimetableCreate(TimetableBase):
    pass

class TimetableUpdate(BaseModel):
    title: Optional[str] = None
    course_id: Optional[int] = None
    faculty_id: Optional[int] = None
    day_of_week: Optional[str] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    location: Optional[str] = None
    notes: Optional[str] = None

class TimetableResponse(TimetableBase):
    id: int

    class Config:
        from_attributes = True

class HolidayBase(BaseModel):
    name: str
    date: date
    description: Optional[str] = None

class HolidayCreate(HolidayBase):
    pass

class HolidayUpdate(BaseModel):
    name: Optional[str] = None
    date: Optional[date] = None
    description: Optional[str] = None

class HolidayResponse(HolidayBase):
    id: int

    class Config:
        from_attributes = True

class ResultBase(BaseModel):
    student_id: int
    course_id: int
    grade: str
    remarks: Optional[str] = None

class ResultCreate(ResultBase):
    pass

class ResultUpdate(BaseModel):
    grade: Optional[str] = None
    remarks: Optional[str] = None

class ResultResponse(ResultBase):
    id: int
    uploaded_at: str

    class Config:
        from_attributes = True

class NoticeBase(BaseModel):
    title: str
    content: str

class NoticeCreate(NoticeBase):
    pass

class NoticeUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None

class NoticeResponse(NoticeBase):
    id: int
    published_at: str

    class Config:
        from_attributes = True
