from sqlalchemy.orm import  Session
from todo_model import Todo
from todo_schema import TodoCreate


def create_todo(db: Session,todo_in: TodoCreate):
    todo = Todo(**todo_in.model_dump())
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return  todo
