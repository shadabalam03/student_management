from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.db.base import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String(100), nullable=False)
    student_id = Column(String(50), unique=True)
    age = Column(Integer)
    email = Column(String(100), unique=True)
    role = Column(String(20), nullable=False, default="student")
    hashed_password = Column(String(255), nullable=False)

    enrollments = relationship("Enrollment", back_populates="student", cascade="all, delete-orphan")
