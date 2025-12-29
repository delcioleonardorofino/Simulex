from fastapi import FastAPI, Response, status, Depends, HTTPException
from fastapi.params import Body
from database.database import Base, engine
from models import *
from routers import users, posts, quizzes, subjects, auth

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get('/')
def feed():   
    return {'This is yor feed'}

app.include_router(users.router)
app.include_router(subjects.router)
app.include_router(auth.router)
