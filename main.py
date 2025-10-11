from fastapi import FastAPI
import todo_router
from database import Base,engine


Base.metadata.create_all(bind=engine)

app = FastAPI(title="TODO APP")

app.include_router(todo_router.router)