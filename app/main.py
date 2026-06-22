from fastapi import FastAPI

from app.db.base import Base
from app.db.session import engine

# Import all models to ensure they are registered on the Base metadata before calling create_all
from app.models.student import Student
from app.models.course import Course
from app.models.enrollment import Enrollment

# Import routers
from app.routers.auth import router as auth_router
from app.routers.students import router as student_router
from app.routers.courses import router as course_router
from app.routers.enrollments import router as enrollment_router
from app.routers.admin import router as admin_router

# Import exception handler helper
from app.utils.exceptions import register_exception_handlers

# Create tables in the database
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Management API",
    description="A clean-architecture REST API for Student, Course, and Enrollment management with JWT Authentication and role-based access control.",
    version="1.0.0"
)

# Register custom exception handlers
register_exception_handlers(app)

# Include routers
app.include_router(auth_router)
app.include_router(student_router)
app.include_router(course_router)
app.include_router(enrollment_router)
app.include_router(admin_router)
