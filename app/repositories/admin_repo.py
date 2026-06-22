from sqlalchemy.orm import Session
from app.models.admin import Faculty, Timetable, Holiday, Result, Notice
from app.schemas.admin import (
    FacultyCreate,
    FacultyUpdate,
    TimetableCreate,
    TimetableUpdate,
    HolidayCreate,
    HolidayUpdate,
    ResultCreate,
    ResultUpdate,
    NoticeCreate,
    NoticeUpdate,
)

class AdminRepository:
    def create_faculty(self, db: Session, faculty: FacultyCreate) -> Faculty:
        db_faculty = Faculty(
            faculty_name=faculty.faculty_name,
            faculty_id=faculty.faculty_id,
            email=faculty.email,
            department=faculty.department,
            designation=faculty.designation,
        )
        db.add(db_faculty)
        db.commit()
        db.refresh(db_faculty)
        return db_faculty

    def get_faculty(self, db: Session, id: int) -> Faculty:
        return db.query(Faculty).filter(Faculty.id == id).first()

    def get_faculty_by_faculty_id(self, db: Session, faculty_id: str) -> Faculty:
        return db.query(Faculty).filter(Faculty.faculty_id == faculty_id).first()

    def list_faculties(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Faculty).offset(skip).limit(limit).all()

    def update_faculty(self, db: Session, db_faculty: Faculty, updates: FacultyUpdate) -> Faculty:
        update_data = updates.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_faculty, key, value)
        db.commit()
        db.refresh(db_faculty)
        return db_faculty

    def delete_faculty(self, db: Session, db_faculty: Faculty) -> None:
        db.delete(db_faculty)
        db.commit()

    def create_timetable(self, db: Session, timetable: TimetableCreate) -> Timetable:
        db_timetable = Timetable(
            title=timetable.title,
            course_id=timetable.course_id,
            faculty_id=timetable.faculty_id,
            day_of_week=timetable.day_of_week,
            start_time=timetable.start_time,
            end_time=timetable.end_time,
            location=timetable.location,
            notes=timetable.notes,
        )
        db.add(db_timetable)
        db.commit()
        db.refresh(db_timetable)
        return db_timetable

    def get_timetable(self, db: Session, id: int) -> Timetable:
        return db.query(Timetable).filter(Timetable.id == id).first()

    def list_timetables(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Timetable).offset(skip).limit(limit).all()

    def update_timetable(self, db: Session, db_timetable: Timetable, updates: TimetableUpdate) -> Timetable:
        update_data = updates.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_timetable, key, value)
        db.commit()
        db.refresh(db_timetable)
        return db_timetable

    def delete_timetable(self, db: Session, db_timetable: Timetable) -> None:
        db.delete(db_timetable)
        db.commit()

    def create_holiday(self, db: Session, holiday: HolidayCreate) -> Holiday:
        db_holiday = Holiday(
            name=holiday.name,
            date=holiday.date,
            description=holiday.description,
        )
        db.add(db_holiday)
        db.commit()
        db.refresh(db_holiday)
        return db_holiday

    def get_holiday(self, db: Session, id: int) -> Holiday:
        return db.query(Holiday).filter(Holiday.id == id).first()

    def list_holidays(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Holiday).offset(skip).limit(limit).all()

    def update_holiday(self, db: Session, db_holiday: Holiday, updates: HolidayUpdate) -> Holiday:
        update_data = updates.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_holiday, key, value)
        db.commit()
        db.refresh(db_holiday)
        return db_holiday

    def delete_holiday(self, db: Session, db_holiday: Holiday) -> None:
        db.delete(db_holiday)
        db.commit()

    def create_result(self, db: Session, result: ResultCreate) -> Result:
        db_result = Result(
            student_id=result.student_id,
            course_id=result.course_id,
            grade=result.grade,
            remarks=result.remarks,
        )
        db.add(db_result)
        db.commit()
        db.refresh(db_result)
        return db_result

    def get_result(self, db: Session, id: int) -> Result:
        return db.query(Result).filter(Result.id == id).first()

    def list_results(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Result).offset(skip).limit(limit).all()

    def update_result(self, db: Session, db_result: Result, updates: ResultUpdate) -> Result:
        update_data = updates.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_result, key, value)
        db.commit()
        db.refresh(db_result)
        return db_result

    def delete_result(self, db: Session, db_result: Result) -> None:
        db.delete(db_result)
        db.commit()

    def create_notice(self, db: Session, notice: NoticeCreate) -> Notice:
        db_notice = Notice(
            title=notice.title,
            content=notice.content,
        )
        db.add(db_notice)
        db.commit()
        db.refresh(db_notice)
        return db_notice

    def get_notice(self, db: Session, id: int) -> Notice:
        return db.query(Notice).filter(Notice.id == id).first()

    def list_notices(self, db: Session, skip: int = 0, limit: int = 100):
        return db.query(Notice).offset(skip).limit(limit).all()

    def update_notice(self, db: Session, db_notice: Notice, updates: NoticeUpdate) -> Notice:
        update_data = updates.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_notice, key, value)
        db.commit()
        db.refresh(db_notice)
        return db_notice

    def delete_notice(self, db: Session, db_notice: Notice) -> None:
        db.delete(db_notice)
        db.commit()
