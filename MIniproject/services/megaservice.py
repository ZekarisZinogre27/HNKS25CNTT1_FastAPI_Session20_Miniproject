from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status
from schemas.schemical import *
from models.Classrooms import *
from models.Students import *

def get_list_data_student(db: Session):
    project_db = db.query(Students).options(joinedload(Students.user))
    return project_db

def create_student(db:Session, student_data= CreateStudents):
    try:
        db_student = Students(**student_data.model_dump())
        db.add(db_student)
        db.commit()
        db.refresh(db_student)
        return db_student
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Lỗi không tìm thấy trong quá trình thêm sinh viên"
        )