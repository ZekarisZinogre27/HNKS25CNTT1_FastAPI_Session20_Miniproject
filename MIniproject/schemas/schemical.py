from pydantic import BaseModel



class GetListStudent(BaseModel):
    student_code= str
    full_name= str
    email= str
        
class Classroom(BaseModel):
    id= int
    class_code= str
    class_name= str

class CreateStudents(BaseModel):
    student_code= str
    full_name= str
    email= str
    class_id= int
    
class CreateStudentsResponse(BaseModel):
    student_code= str
    full_name= str
    email= str
    class_id= int
    
    class Config:
        from_attributes = True