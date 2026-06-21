from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from app.db.base import Base

class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    course_code = Column(String(50), unique=True, index=True, nullable=False)
    course_name = Column(String(100), nullable=False)
    description = Column(String(255), nullable=True)
    credits = Column(Integer, default=3)

    enrollments = relationship("Enrollment", back_populates="course", cascade="all, delete-orphan")
