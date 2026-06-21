from pydantic import BaseModel
from typing import Optional

class CourseBase(BaseModel):
    course_code: str
    course_name: str
    description: Optional[str] = None
    credits: int = 3

class CourseCreate(CourseBase):
    pass

class CourseUpdate(BaseModel):
    course_code: Optional[str] = None
    course_name: Optional[str] = None
    description: Optional[str] = None
    credits: Optional[int] = None

class CourseResponse(CourseBase):
    id: int

    class Config:
        from_attributes = True
