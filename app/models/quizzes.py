from database.database import Base
from models.subjects import Subject
from sqlalchemy.orm import relationship
from sqlalchemy import Column, Integer, String, ForeignKey, Enum
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.sql.expression import text

class Quizz(Base):
    
    __tablename__='quizzes'
    
    id = Column(Integer, primary_key=True, nullable=False)
    title = Column(String, nullable=False)
    duration = Column(Integer, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'), nullable=False)
    modified_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'), nullable=False)
    created_by = Column(Integer, ForeignKey('users.id'), index = True, nullable=False)
    subject_id = Column(Integer, ForeignKey('subjects.id'), index=True, nullable=False)
    creator = relationship('User', back_populates='quizz')
    subject = relationship('Subject', back_populates='quizz')
    question = relationship('Question', back_populates='quizz')