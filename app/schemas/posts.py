from pydantic import BaseModel
from typing import List, Dict

class PostBase(BaseModel):
    
    type: str
    sentence: str
    options: list[str] = None
    
class PostResponse(BaseModel):
    
    id: int
    type: str
    sentence: str
    options: list[str] = None
    
    class Config():
        orm_mode=True