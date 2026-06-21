from sqlalchemy.orm import Session
from app.models.course import Course
from app.schemas.course import CourseCreate, CourseUpdate

class CourseRepository:
    def create(self, db: Session, course: CourseCreate) -> Course:
        db_course = Course(
            course_code=course.course_code,
            course_name=course.course_name,
            description=course.description,
            credits=course.credits
        )
        db.add(db_course)
        db.commit()
        db.refresh(db_course)
        return db_course

    def get_by_id(self, db: Session, id: int) -> Course:
        return db.query(Course).filter(Course.id == id).first()

    def get_by_code(self, db: Session, course_code: str) -> Course:
        return db.query(Course).filter(Course.course_code == course_code).first()

    def list(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Course).offset(skip).limit(limit).all()

    def update(self, db: Session, db_course: Course, updates: CourseUpdate) -> Course:
        update_data = updates.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_course, key, value)
        db.commit()
        db.refresh(db_course)
        return db_course

    def delete(self, db: Session, db_course: Course) -> None:
        db.delete(db_course)
        db.commit()
