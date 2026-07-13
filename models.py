from database import Base
from sqlalchemy import Column,String,Integer

class ClassBase(Base):
    __tablename__ = "class_sections"
    id = Column(Integer,primary_key=True,index=True,autoincrement=True)
    subject_name = Column(String(100),nullable=False)
    class_code = Column(String(50),nullable=False)   
    teacher_name = Column(String(100),nullable=False)   
    student_count =Column(Integer,nullable=False)