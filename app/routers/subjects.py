from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database.database import get_db
from models.subjects import Subject
from schemas.subjects import SubjectBase
from utils.oauth2 import get_current_user
from services.update import update_object


router = APIRouter(
    tags = ['subjects']
)


@router.get('/subjects')
def get_subjects(name: str = None, 
                 category: str = None, 
                 db: Session = Depends(get_db),
                 current_user: int = Depends(get_current_user)):
    
    print(current_user.id)
    print(current_user.email)
    query = db.query(Subject)
    
    if name:
        name = name.capitalize()
        query = query.filter(Subject.name.like(f"%{name}%"))
    if category:
        category = category.title()
        query = query.filter(Subject.category.like(f"%{category}%"))
    
    subjects = query.all()
    
    return subjects

@router.post('/subjects')
def  create_subject(subject: SubjectBase, 
                    db: Session = Depends(get_db), 
                    current_user: int = Depends(get_current_user)):
    
    
    new_sub = Subject(**subject.dict())
    
    db.add(new_sub)
    db.commit()
    db.refresh(new_sub)
    
    return new_sub

@router.patch('/subjects/{subject_id}')
def update_subject(subject_id: int,
                   subject: SubjectBase,
                   db: Session = Depends(get_db),
                   current_user: int = Depends(get_current_user)):
    
    subject_query = db.query(Subject).filter(Subject.id == subject_id).first()
    
    if not subject_query:
        raise HTTPException(404, detail=f'Subject with id {subject_id} not found!')
    
    # subject_query.name = subject.name
    # subject_query.description = subject.description
    # subject_query.category = subject.category
    
    subject_query = update_object(subject_query, subject)
    
    
    db.commit()
    db.refresh(subject_query)
    
    return subject_query