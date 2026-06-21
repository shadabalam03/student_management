from sqlalchemy.orm import Session
from app.repositories.enrollment_repo import EnrollmentRepository
from app.repositories.student_repo import StudentRepository
from app.repositories.course_repo import CourseRepository
from app.schemas.enrollment import EnrollmentCreate, EnrollmentUpdate
from app.utils.exceptions import NotFoundException, AlreadyExistsException
from app.models.enrollment import Enrollment

class EnrollmentService:
    def __init__(self):
        self.repo = EnrollmentRepository()
        self.student_repo = StudentRepository()
        self.course_repo = CourseRepository()

    def enroll_student(self, db: Session, enrollment: EnrollmentCreate) -> Enrollment:
        student = self.student_repo.get_by_id(db, enrollment.student_id)
        if not student:
            raise NotFoundException(f"Student with ID {enrollment.student_id} not found")
        
        course = self.course_repo.get_by_id(db, enrollment.course_id)
        if not course:
            raise NotFoundException(f"Course with ID {enrollment.course_id} not found")
            
        existing = self.repo.get_by_student_and_course(db, enrollment.student_id, enrollment.course_id)
        if existing:
            raise AlreadyExistsException(f"Student is already enrolled in this course")
            
        return self.repo.create(db, enrollment)

    def get_enrollment(self, db: Session, id: int) -> Enrollment:
        enrollment = self.repo.get_by_id(db, id)
        if not enrollment:
            raise NotFoundException(f"Enrollment with ID {id} not found")
        return enrollment

    def list_enrollments(self, db: Session, skip: int = 0, limit: int = 100):
        return self.repo.list(db, skip, limit)

    def list_by_student(self, db: Session, student_id: int, skip: int = 0, limit: int = 100):
        student = self.student_repo.get_by_id(db, student_id)
        if not student:
            raise NotFoundException(f"Student with ID {student_id} not found")
        return self.repo.list_by_student(db, student_id, skip, limit)

    def list_by_course(self, db: Session, course_id: int, skip: int = 0, limit: int = 100):
        course = self.course_repo.get_by_id(db, course_id)
        if not course:
            raise NotFoundException(f"Course with ID {course_id} not found")
        return self.repo.list_by_course(db, course_id, skip, limit)

    def update_grade(self, db: Session, id: int, updates: EnrollmentUpdate) -> Enrollment:
        db_enrollment = self.get_enrollment(db, id)
        return self.repo.update(db, db_enrollment, updates)

    def drop_course(self, db: Session, id: int) -> None:
        db_enrollment = self.get_enrollment(db, id)
        self.repo.delete(db, db_enrollment)
