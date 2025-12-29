from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import List, Dict


class UserBase(BaseModel):
    
    name: str
    email: EmailStr
    password: str
    role: str = 'student' 
    
class UserResponse(BaseModel):
    
    id: int
    name: str = None
    email: str 
    role : str
    created_at: datetime
    modified_at: datetime
    
    class Config():
        orm_mode = True

class UserLog(BaseModel):
    
    email: EmailStr
    password: str
    