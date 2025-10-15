from sqlalchemy.orm import  Session
from todo_model import Todo
from todo_schema import TodoCreate,TodoUpdate


def create_todo(db: Session,todo_in: TodoCreate):
    todo = Todo(**todo_in.model_dump())
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return  todo

def get_all_todos(db: Session,skip: int = 0, limit: int = 10):
    return db.query(Todo).offset(skip).limit(limit).all()

def get_todo(db: Session, todo_id: int):
    return  db.query(Todo).filter(Todo.id==todo_id).first()

def update_todo(db:Session,todo_id:int,todo_in:TodoUpdate):
    todo = get_todo(db, todo_id)
    if not todo:
        return None
    for key,value in todo_in.model_dump(exclude_unset=True).items():
        setattr(todo, key, value)

    db.commit()
    db.refresh(todo)
    return todo

