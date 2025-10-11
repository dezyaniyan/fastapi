from fastapi import APIRouter,Depends,HTTPException
from  sqlalchemy.orm import Session
from database import get_db
from todo_schema import TodoCreate,TodoOut
from todo_crud import create_todo

router = APIRouter(prefix="/todos", tags=["todos"])

@router.post("/create", response_model=TodoOut)
async def create_todo_route(todo_in: TodoCreate, db: Session = Depends(get_db)):
    return create_todo(db, todo_in)
