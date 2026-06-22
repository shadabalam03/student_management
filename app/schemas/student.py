from enum import Enum
from pydantic import BaseModel, EmailStr
from typing import Optional

class UserRole(str, Enum):
    admin = "admin"
    student = "student"

class StudentBase(BaseModel):
    student_name: str
    student_id: str
    age: int
    email: EmailStr
    role: UserRole = UserRole.student

class StudentCreate(StudentBase):
    password: str

class StudentUpdate(BaseModel):
    student_name: Optional[str] = None
    age: Optional[int] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    role: Optional[UserRole] = None

class StudentResponse(StudentBase):
    id: int

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    student_id: Optional[str] = None
    role: Optional[UserRole] = None
    id: Optional[int] = None
