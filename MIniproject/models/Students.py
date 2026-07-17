from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Students(Base):
    __tablename__="student"
    id= Column(Integer, primary_key=True, autoincrement=True)
    student_code= Column(String, nullable=False)
    full_name= Column(String, nullable=False)
    email= Column(String, nullable=False, unique=True)
    class_id= Column(Integer, ForeignKey("classroomid"), nullable=False)
    
    class_id= relationship("Classrooms", back_populates="student")