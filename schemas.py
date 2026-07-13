from pydantic import BaseModel,Field

class ClassCreate(BaseModel):
    subject_name:str = Field(max_length=100)
    class_code:str = Field(max_length=50)
    teacher_name:str = Field(max_length=100)
    student_count:int

class ClassUpdate(BaseModel):
    subject_name:str = Field(max_length=100)
    class_code:str = Field(max_length=50)
    teacher_name:str = Field(max_length=100)
    student_count:int
