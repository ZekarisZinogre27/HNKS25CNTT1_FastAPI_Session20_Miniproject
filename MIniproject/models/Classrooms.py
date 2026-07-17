from sqlalchemy import Column, Integer, String
from database import Base

class Classrooms(Base):
    __tablename__="classroomid"
    id= Column(Integer, primary_key=True, autoincrement=True)
    class_code= Column(String, unique=True, nullable=False)
    class_name= Column(String, nullable=False)