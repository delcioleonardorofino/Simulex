from database.database import Base
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, ForeignKey, Enum
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text

class Question(Base):
    
    tipos = {
        ...
    }
    
    __tablename__ = 'questions'
    
    id = Column(Integer, primary_key=True, nullable=False)
    type = Column(String, nullable=False)
    question_text = Column(String, nullable=False)
    image_url = Column(String, nullable=True)
    quizz_id = Column(Integer, ForeignKey('quizzes.id'), index=True, nullable=False)
    quizz = relationship('Quizz', back_populates='question')