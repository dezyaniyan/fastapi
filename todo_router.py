from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from todo_schema import TodoCreate, TodoOut,PaginatedTodo
from todo_crud import create_todo, get_all_todos
from todo_model import Todo

router = APIRouter(prefix="/todos", tags=["todos"])


@router.post("/create", response_model=TodoOut)
async def create_todo_route(todo_in: TodoCreate, db: Session = Depends(get_db)):
    return create_todo(db, todo_in)


@router.get("/all", response_model=PaginatedTodo)
def list_todos_route(db: Session = Depends(get_db),
                     skip: int = Query(0, ge=0, description='تعداد ردیف های که باید رد شود'),
                     limit:int=Query(10,le=100,description="محدودیت ردیف های که باید برگردد")):
    todos=get_all_todos(db,skip=skip,limit=limit)
    total=db.query(Todo).count()
    return {
        "total": total,
        'skip': skip,
        'limit': limit,
        'data': todos
    }
