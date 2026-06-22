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

class StudentCreate(StudentBase):
    password: str
    role: Optional[UserRole] = UserRole.student

class StudentUpdate(BaseModel):
    student_name: Optional[str] = None
    age: Optional[int] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    role: Optional[UserRole] = None

class StudentResponse(StudentBase):
    id: int
    role: UserRole

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    student_id: Optional[str] = None
    role: Optional[UserRole] = None
