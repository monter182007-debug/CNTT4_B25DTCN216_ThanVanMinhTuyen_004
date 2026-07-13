from fastapi import FastAPI,Depends
from database import Base,engine,get_db
from sqlalchemy import text
from sqlalchemy.orm import Session
from schemas import ClassCreate,ClassUpdate
from services import get_class_sections_all as ga,search_class_sections_by_subject as sc,get_class_sections_by_id as gc,create_class as cc,update_class as uc,delete_class as dc

app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.get('/test_connection')
def get_test_connnection(db:Session=Depends(get_db)):
    try:
        db.execute(text('SELECT 1'))
        return {
            "message":"Success"
        }
    except:
        return {
            "message":"Success"
        }

@app.get('/class-sections')
def get_class_sections_all(db:Session=Depends(get_db)):
    classes = ga(db=db)
    return classes

@app.get('/class-sections/search')
def search_class_sections_by_subject(subject_name:str,db:Session=Depends(get_db)):
    classes = sc(db=db,subject_name=subject_name)
    return classes

@app.get('/class-sections/{section_id}')
def get_class_sections_by_id(section_id:int,db:Session=Depends(get_db)):
    find_class = gc(db=db,section_id=section_id)
    return find_class

@app.post('/class-sections')
def create_class(class_data:ClassCreate,db:Session=Depends(get_db)):
    new_class = cc(db=db,class_data=class_data)
    return new_class

@app.put('/class-sections/{section_id}')
def update_class(section_id:int,update_class:ClassUpdate,db:Session=Depends(get_db)):
    update_class = uc(db=db,update_class=update_class,section_id=section_id)
    return update_class

@app.delete('/class-sections/{section_id}')
def delete_class(section_id:int,db:Session=Depends(get_db)):
    delete_class=dc(db=db,section_id=section_id)
    return delete_class

