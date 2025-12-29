from jose import jwt, JWTError
from datetime import datetime, timedelta
from models.users import User
from database.database import get_db
from sqlalchemy.orm import Session
from schemas.token import TokenData
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer


oauth2_scheme = OAuth2PasswordBearer('login')

SECRET_KEY = "kdnjdbckdihchdvkyvbvfbvibuvyegisnjcbydvcoiwugcygdyvygcwjbcvsyyuwgygxiwb"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def create_access_token(data: dict):
    
    to_encode = data.copy()
    
    expiration = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp" : expiration})
    

    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    
    return encoded_jwt

def verify_access_token(token: str, credentials_exception):
    
    try: 
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    
        id: str = payload.get("user_id")
        
        if not id:
            raise credentials_exception
        
        token_data = TokenData(id = id)
    
    except JWTError:
        raise credentials_exception
    
    return token_data
    
    
def get_current_user(token: str = Depends(oauth2_scheme),
                     db: Session = Depends(get_db)):
    
    credentials_exception = HTTPException(
        401, detail='Could not validate credentials!', 
        headers={"WWW-Authenticate" : "Bearer"})
    
    token = verify_access_token(token, credentials_exception)
    
    user = db.query(User).filter(User.id == token.id).first()
    
    return user 