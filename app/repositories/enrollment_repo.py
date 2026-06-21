from sqlalchemy.orm import Session
from app.models.enrollment import Enrollment
from app.schemas.enrollment import EnrollmentCreate, EnrollmentUpdate

class EnrollmentRepository:
    def create(self, db: Session, enrollment: EnrollmentCreate) -> Enrollment:
        db_enrollment = Enrollment(
            student_id=enrollment.student_id,
            course_id=enrollment.course_id
        )
        db.add(db_enrollment)
        db.commit()
        db.refresh(db_enrollment)
        return db_enrollment

    def get_by_id(self, db: Session, id: int) -> Enrollment:
        return db.query(Enrollment).filter(Enrollment.id == id).first()

    def get_by_student_and_course(self, db: Session, student_id: int, course_id: int) -> Enrollment:
        return db.query(Enrollment).filter(
            Enrollment.student_id == student_id,
            Enrollment.course_id == course_id
        ).first()

    def list(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Enrollment).offset(skip).limit(limit).all()

    def list_by_student(self, db: Session, student_id: int, skip: int = 0, limit: int = 100):
        return db.query(Enrollment).filter(Enrollment.student_id == student_id).offset(skip).limit(limit).all()

    def list_by_course(self, db: Session, course_id: int, skip: int = 0, limit: int = 100):
        return db.query(Enrollment).filter(Enrollment.course_id == course_id).offset(skip).limit(limit).all()

    def update(self, db: Session, db_enrollment: Enrollment, updates: EnrollmentUpdate) -> Enrollment:
        update_data = updates.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_enrollment, key, value)
        db.commit()
        db.refresh(db_enrollment)
        return db_enrollment

    def delete(self, db: Session, db_enrollment: Enrollment) -> None:
        db.delete(db_enrollment)
        db.commit()
