from sqlalchemy import Column, Integer, String, BOOLEAN
from database import Base


class Todo(Base):
    __tablename__ = 'todo_table'

    id = Column(Integer, primary_key=True,index=True)
    title= Column(String(250), nullable=False)
    description= Column(String(300), nullable=False)
    completed= Column(BOOLEAN, default=False)