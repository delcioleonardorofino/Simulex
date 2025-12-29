from database.database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from sqlalchemy.orm import relationship

class Post(Base):
    
    __tablename__ = 'posts'
    
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    typeof = Column(String)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'), nullable=False)
    modified_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'), nullable=False)
    
    def __str__(self):
        return f'post_id : {self.id}, typeof : {self.typeof}'

    
    