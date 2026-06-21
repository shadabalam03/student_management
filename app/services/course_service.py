from sqlalchemy.orm import Session
from app.repositories.course_repo import CourseRepository
from app.schemas.course import CourseCreate, CourseUpdate
from app.utils.exceptions import NotFoundException, AlreadyExistsException
from app.models.course import Course

class CourseService:
    def __init__(self):
        self.repo = CourseRepository()

    def create_course(self, db: Session, course: CourseCreate) -> Course:
        if self.repo.get_by_code(db, course.course_code):
            raise AlreadyExistsException(f"Course with code '{course.course_code}' already exists")
        return self.repo.create(db, course)

    def get_course(self, db: Session, id: int) -> Course:
        course = self.repo.get_by_id(db, id)
        if not course:
            raise NotFoundException(f"Course with ID {id} not found")
        return course

    def get_course_by_code(self, db: Session, code: str) -> Course:
        course = self.repo.get_by_code(db, code)
        if not course:
            raise NotFoundException(f"Course with code {code} not found")
        return course

    def list_courses(self, db: Session, skip: int = 0, limit: int = 100):
        return self.repo.list(db, skip, limit)

    def update_course(self, db: Session, id: int, updates: CourseUpdate) -> Course:
        db_course = self.get_course(db, id)
        
        if updates.course_code and updates.course_code != db_course.course_code:
            if self.repo.get_by_code(db, updates.course_code):
                raise AlreadyExistsException(f"Course with code '{updates.course_code}' already exists")
                
        return self.repo.update(db, db_course, updates)

    def delete_course(self, db: Session, id: int) -> None:
        db_course = self.get_course(db, id)
        self.repo.delete(db, db_course)
