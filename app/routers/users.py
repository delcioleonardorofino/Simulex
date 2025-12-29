from fastapi import APIRouter, HTTPException, Depends
import models.users, database.database as database
from schemas.users import UserResponse, UserBase
from sqlalchemy.orm import Session
from typing import List, Dict
from utils.utils import hash


router = APIRouter(
    tags=['users'],
)

@router.get('/users', response_model=List[UserResponse])
def get_users(username: str = None, 
              db: Session = Depends(database.get_db)):
    
    if username:
        users = db.query(models.users.User).filter(models.users.User.name == username).all()
        
        if users == []:
            raise HTTPException(404, detail='Users with name provided not found!')
        
        return users

    
    users = db.query(models.users.User).all()
    
    return  users


@router.post('/users', response_model=UserResponse)
def create_user(user: UserBase, 
                db: Session = Depends(database.get_db)):
    
    password = hash(user.password)
    user.password = password
    
    new_user = models.users.User(**user.dict()) # creates a instance of the class User defined in models, giving it the body values passed by the user to its parameters
   
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user
    