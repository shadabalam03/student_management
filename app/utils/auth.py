import os
from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.repositories.student_repo import StudentRepository
from app.schemas.student import UserRole
from app.utils.exceptions import UnauthorizedException, ForbiddenException

SECRET_KEY = os.getenv("SECRET_KEY", "super-secret-key-student-management-api-2026")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
oauth2_scheme_optional = OAuth2PasswordBearer(tokenUrl="token", auto_error=False)


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    now = datetime.now(timezone.utc)
    if expires_delta:
        expire = now + expires_delta
    else:
        expire = now + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


def get_current_user(db: Session = Depends(get_db), token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        student_id: Optional[str] = payload.get("sub")
        if student_id is None:
            raise UnauthorizedException("Could not validate credentials")
        student = StudentRepository().get_by_student_id(db, student_id)
        if not student:
            raise UnauthorizedException("Could not validate credentials")
        return student
    except JWTError:
        raise UnauthorizedException("Could not validate credentials")


def get_current_user_optional(db: Session = Depends(get_db), token: Optional[str] = Depends(oauth2_scheme_optional)):
    if token is None:
        return None
    return get_current_user(db, token)


def get_current_student_id(current_user = Depends(get_current_user)):
    return current_user.id


def get_current_admin(current_user = Depends(get_current_user)):
    if current_user.role != UserRole.admin.value:
        raise ForbiddenException("Admin role required")
    return current_user


def get_current_student(current_user = Depends(get_current_user)):
    if current_user.role != UserRole.student.value:
        raise ForbiddenException("Student role required")
    return current_user
