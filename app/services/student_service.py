from sqlalchemy.orm import Session
from app.repositories.student_repo import StudentRepository
from app.schemas.student import StudentCreate, StudentUpdate
from app.utils.auth import hash_password
from app.utils.exceptions import NotFoundException, AlreadyExistsException
from app.models.student import Student

class StudentService:
    def __init__(self):
        self.repo = StudentRepository()

    def create_student(self, db: Session, student: StudentCreate) -> Student:
        if self.repo.get_by_student_id(db, student.student_id):
            raise AlreadyExistsException(f"Student with ID '{student.student_id}' already exists")
        if self.repo.get_by_email(db, student.email):
            raise AlreadyExistsException(f"Student with email '{student.email}' already exists")
        
        hashed_password = hash_password(student.password)
        return self.repo.create(db, student, hashed_password)

    def get_student(self, db: Session, id: int) -> Student:
        student = self.repo.get_by_id(db, id)
        if not student:
            raise NotFoundException(f"Student with DB ID {id} not found")
        return student

    def get_student_by_student_id(self, db: Session, student_id: str) -> Student:
        student = self.repo.get_by_student_id(db, student_id)
        if not student:
            raise NotFoundException(f"Student with ID {student_id} not found")
        return student

    def list_students(self, db: Session, skip: int = 0, limit: int = 100):
        return self.repo.list(db, skip, limit)

    def update_student(self, db: Session, id: int, updates: StudentUpdate) -> Student:
        db_student = self.get_student(db, id)
        
        if updates.email and updates.email != db_student.email:
            if self.repo.get_by_email(db, updates.email):
                raise AlreadyExistsException(f"Student with email '{updates.email}' already exists")
                
        hashed = None
        if updates.password:
            hashed = hash_password(updates.password)
            
        return self.repo.update(db, db_student, updates, hashed)

    def delete_student(self, db: Session, id: int) -> None:
        db_student = self.get_student(db, id)
        self.repo.delete(db, db_student)
