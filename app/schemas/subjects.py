from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class SubjectBase(BaseModel):
    name : str
    description: Optional[str] = None
    category: Optional[str] = None
    
class SubjectOut(SubjectBase):
    id: int
    crated_at: datetime
    modified_at: datetime
    
    class Config():
        orm_mode = True