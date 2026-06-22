from sqlalchemy.orm import Session
from app.models.student import Student
from app.schemas.student import StudentCreate, StudentUpdate

class StudentRepository:
    def create(self, db: Session, student: StudentCreate, hashed_password: str, role: str = "student") -> Student:
        db_student = Student(
            student_name=student.student_name,
            student_id=student.student_id,
            age=student.age,
            email=student.email,
            role=role,
            hashed_password=hashed_password
        )
        db.add(db_student)
        db.commit()
        db.refresh(db_student)
        return db_student

    def get_by_id(self, db: Session, id: int) -> Student:
        return db.query(Student).filter(Student.id == id).first()

    def get_by_student_id(self, db: Session, student_id: str) -> Student:
        return db.query(Student).filter(Student.student_id == student_id).first()

    def get_by_email(self, db: Session, email: str) -> Student:
        return db.query(Student).filter(Student.email == email).first()

    def get_by_role(self, db: Session, role: str):
        return db.query(Student).filter(Student.role == role).all()

    def list(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Student).offset(skip).limit(limit).all()

    def count(self, db: Session) -> int:
        return db.query(Student).count()

    def update(self, db: Session, db_student: Student, updates: StudentUpdate, hashed_password: str = None) -> Student:
        update_data = updates.model_dump(exclude_unset=True)
        if "password" in update_data:
            del update_data["password"]

        for key, value in update_data.items():
            setattr(db_student, key, value)

        if hashed_password:
            db_student.hashed_password = hashed_password

        db.commit()
        db.refresh(db_student)
        return db_student

    def delete(self, db: Session, db_student: Student) -> None:
        db.delete(db_student)
        db.commit()
