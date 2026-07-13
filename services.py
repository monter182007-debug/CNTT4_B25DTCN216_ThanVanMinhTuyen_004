from sqlalchemy.orm import Session
from models import ClassBase
from fastapi import HTTPException,status
from schemas import ClassCreate,ClassUpdate
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from typing import Optional,Any

def create_response(status_code:int,error: str| None= None, message: str| None= None,data:Optional[Any]=None):
    return JSONResponse(
        status_code=status_code,
        content={
            "status_code":status_code,
            "error":error,
            "message":message,
            "data":data
        }
    )

def get_class_sections_all(db:Session):
    classes = db.query(ClassBase).all()
    return create_response(status_code=200,message="Lấy danh sách thành công",data=jsonable_encoder(classes))


def get_class_sections_by_id(db:Session,section_id:int):
    find_class = db.query(ClassBase).filter(ClassBase.id == section_id).first()

    if not find_class:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=" Không tìm thấy lớp học phần"
        )
    return create_response(status_code=200,message="Lấy thông tin chi tiết lớp học theo id thành công",data=jsonable_encoder(find_class))


def create_class(db:Session,class_data:ClassCreate):
    new_class = ClassBase(**class_data.model_dump())

    db.add(new_class)
    db.commit()
    db.refresh(new_class)
    return create_response(status_code=201,message="Thêm mới một lớp học phần thành công",data=jsonable_encoder(new_class))


def update_class(db:Session,update_class:ClassUpdate,section_id:int):
    find_class = db.query(ClassBase).filter(ClassBase.id == section_id).first()

    if not find_class:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=" Không tìm thấy lớp học phần"
        )
    
    update_dict = update_class.model_dump(exclude_unset=True)

    for key,value in update_dict.items():
        setattr(find_class,key,value)

    db.commit()
    db.refresh(find_class)
    return create_response(status_code=200,message="Cập nhật danh sách thành công",data=jsonable_encoder(find_class))

def delete_class(db:Session,section_id:int):
    find_class = db.query(ClassBase).filter(ClassBase.id == section_id).first()

    if not find_class:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=" Không tìm thấy lớp học phần"
        )
    
    db.delete(find_class)
    db.commit()
    return create_response(status_code=204,message="Xóa lớp học thành công",data=jsonable_encoder(find_class))

def search_class_sections_by_subject(db:Session,subject_name:str):
    keyword = f"%{subject_name}%"
    classes = db.query(ClassBase).filter(ClassBase.subject_name.ilike(keyword)).all()
    return create_response(status_code=200,message="Đã tìm thấy danh sách lớp học",data=jsonable_encoder(classes))