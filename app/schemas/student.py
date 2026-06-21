from pydantic import BaseModel, EmailStr
from typing import Optional

class StudentBase(BaseModel):
    student_name: str
    student_id: str
    age: int
    email: EmailStr

class StudentCreate(StudentBase):
    password: str

class StudentUpdate(BaseModel):
    student_name: Optional[str] = None
    age: Optional[int] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None

class StudentResponse(StudentBase):
    id: int

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    student_id: Optional[str] = None