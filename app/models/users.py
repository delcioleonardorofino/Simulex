from database.database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text
from sqlalchemy.orm import relationship

class User(Base):
    
    __tablename__='users'
    
    id = Column(Integer, primary_key=True)
    email = Column(String, nullable = False, index=True, unique=True)
    name = Column(String(32), nullable=False, unique=True)
    password = Column(String, nullable = False, index=True)
    role = Column(String(32), default='student', nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'), nullable=False)
    modified_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'))
    quizz = relationship('Quizz', back_populates='creator')
    
    def __str__(self):
        return f'User_id : {self.id}, Username : {self.name}'
    
