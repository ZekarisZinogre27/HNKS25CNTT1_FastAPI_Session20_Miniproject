from schemas.schemical import *
from services.megaservice import *
from database import *

def get_all_student_list():
    if not get_list_data_student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy danh sách student(danh sách rỗng)"
        )
    return get_list_data_student

# def create_student_in_class():