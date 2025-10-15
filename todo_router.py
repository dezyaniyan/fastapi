from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from todo_schema import TodoCreate, TodoOut, PaginatedTodo, TodoUpdate
from todo_crud import create_todo, get_all_todos,get_todo,update_todo
from todo_model import Todo

router = APIRouter(prefix="/todos", tags=["todos"])


@router.post("/create", response_model=TodoOut,status_code=201)
async def create_todo_route(todo_in: TodoCreate, db: Session = Depends(get_db)):
    return create_todo(db, todo_in)


@router.get("/all", response_model=PaginatedTodo)
async def list_todos_route(db: Session = Depends(get_db),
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

@router.get('/{todo_id}', response_model=TodoOut)
async def get_todo_route(todo_id:int, db: Session = Depends(get_db)):
    todo = get_todo(db, todo_id)
    if not todo :
        raise HTTPException(status_code=404,detail='این مقدار وجود ندارد')
    return todo

@router.put("/{todo_id}", response_model=TodoOut)
async def update_todo_route(todo_id:int,todo_in:TodoUpdate, db: Session = Depends(get_db)):
    todo=update_todo(db, todo_id, todo_in)
    if not todo:
        raise HTTPException(status_code=404,detail='این مقدار وجود ندارد')
    return todo


