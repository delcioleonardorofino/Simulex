from fastapi import APIRouter, Depends, HTTPException, Response
from database.database import get_db
from schemas.users import UserLog
from models.users import User
from sqlalchemy.orm import Session
from utils.utils import verify
from utils.oauth2 import create_access_token

router = APIRouter(tags = ["Authenticate"])

@router.post('/login')
def login(user_credentials: UserLog, 
          db: Session = Depends(get_db)):
    
    #check if user exists
    user = db.query(User).filter(User.email==user_credentials.email).first()
    
    if not user:
        raise HTTPException(403, detail='Wrong Credentials!')
    
    
    pass_verification = verify(user_credentials.password, user.password)
    
    if not pass_verification:
        raise HTTPException(403, detail='Wrong credentials!')
    
    access_token = create_access_token({
        "user_id" : user.id,
        "user_email" : user.email
    })
    
    return {"access_token" : access_token, 
            "token_type" : 'bearer'}