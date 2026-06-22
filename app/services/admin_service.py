from sqlalchemy.orm import Session
from app.repositories.admin_repo import AdminRepository
from app.utils.exceptions import NotFoundException, AlreadyExistsException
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

class AdminService:
    def __init__(self):
        self.repo = AdminRepository()

    def create_faculty(self, db: Session, faculty: FacultyCreate) -> Faculty:
        if self.repo.get_faculty_by_faculty_id(db, faculty.faculty_id):
            raise AlreadyExistsException(f"Faculty with ID '{faculty.faculty_id}' already exists")
        return self.repo.create_faculty(db, faculty)

    def list_faculties(self, db: Session, skip: int = 0, limit: int = 100):
        return self.repo.list_faculties(db, skip=skip, limit=limit)

    def get_faculty(self, db: Session, id: int) -> Faculty:
        faculty = self.repo.get_faculty(db, id)
        if not faculty:
            raise NotFoundException(f"Faculty with ID {id} not found")
        return faculty

    def update_faculty(self, db: Session, id: int, updates: FacultyUpdate) -> Faculty:
        faculty = self.get_faculty(db, id)
        return self.repo.update_faculty(db, faculty, updates)

    def delete_faculty(self, db: Session, id: int) -> None:
        faculty = self.get_faculty(db, id)
        self.repo.delete_faculty(db, faculty)

    def create_timetable(self, db: Session, timetable: TimetableCreate) -> Timetable:
        return self.repo.create_timetable(db, timetable)

    def list_timetables(self, db: Session, skip: int = 0, limit: int = 100):
        return self.repo.list_timetables(db, skip=skip, limit=limit)

    def get_timetable(self, db: Session, id: int) -> Timetable:
        timetable = self.repo.get_timetable(db, id)
        if not timetable:
            raise NotFoundException(f"Timetable with ID {id} not found")
        return timetable

    def update_timetable(self, db: Session, id: int, updates: TimetableUpdate) -> Timetable:
        timetable = self.get_timetable(db, id)
        return self.repo.update_timetable(db, timetable, updates)

    def delete_timetable(self, db: Session, id: int) -> None:
        timetable = self.get_timetable(db, id)
        self.repo.delete_timetable(db, timetable)

    def create_holiday(self, db: Session, holiday: HolidayCreate) -> Holiday:
        return self.repo.create_holiday(db, holiday)

    def list_holidays(self, db: Session, skip: int = 0, limit: int = 100):
        return self.repo.list_holidays(db, skip=skip, limit=limit)

    def get_holiday(self, db: Session, id: int) -> Holiday:
        holiday = self.repo.get_holiday(db, id)
        if not holiday:
            raise NotFoundException(f"Holiday with ID {id} not found")
        return holiday

    def update_holiday(self, db: Session, id: int, updates: HolidayUpdate) -> Holiday:
        holiday = self.get_holiday(db, id)
        return self.repo.update_holiday(db, holiday, updates)

    def delete_holiday(self, db: Session, id: int) -> None:
        holiday = self.get_holiday(db, id)
        self.repo.delete_holiday(db, holiday)

    def create_result(self, db: Session, result: ResultCreate) -> Result:
        return self.repo.create_result(db, result)

    def list_results(self, db: Session, skip: int = 0, limit: int = 100):
        return self.repo.list_results(db, skip=skip, limit=limit)

    def get_result(self, db: Session, id: int) -> Result:
        result = self.repo.get_result(db, id)
        if not result:
            raise NotFoundException(f"Result with ID {id} not found")
        return result

    def update_result(self, db: Session, id: int, updates: ResultUpdate) -> Result:
        result = self.get_result(db, id)
        return self.repo.update_result(db, result, updates)

    def delete_result(self, db: Session, id: int) -> None:
        result = self.get_result(db, id)
        self.repo.delete_result(db, result)

    def create_notice(self, db: Session, notice: NoticeCreate) -> Notice:
        return self.repo.create_notice(db, notice)

    def list_notices(self, db: Session, skip: int = 0, limit: int = 100):
        return self.repo.list_notices(db, skip=skip, limit=limit)

    def get_notice(self, db: Session, id: int) -> Notice:
        notice = self.repo.get_notice(db, id)
        if not notice:
            raise NotFoundException(f"Notice with ID {id} not found")
        return notice

    def update_notice(self, db: Session, id: int, updates: NoticeUpdate) -> Notice:
        notice = self.get_notice(db, id)
        return self.repo.update_notice(db, notice, updates)

    def delete_notice(self, db: Session, id: int) -> None:
        notice = self.get_notice(db, id)
        self.repo.delete_notice(db, notice)
