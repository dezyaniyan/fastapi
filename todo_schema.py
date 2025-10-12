from pydantic import BaseModel
from typing import List

class TodoCreate(BaseModel):
    title: str
    description: str

class TodoUpdate(BaseModel):
    title: str | None = None
    description: str | None
    completed: bool | None = None


class TodoOut(TodoCreate):
    id:int
    completed: bool

    class Config:
        from_attributes=True

class PaginatedTodo(BaseModel):
    total: int
    skip: int
    limit: int
    data: List[TodoOut]