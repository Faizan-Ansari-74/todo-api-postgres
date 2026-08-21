import email

from pydantic import BaseModel, Field, AfterValidator
from typing import Optional
from datetime import datetime
from typing import Annotated

class TodoCreate(BaseModel):
    todo_title: str
    todo_description: str
    is_completed: bool=False

        # todo.title = todo_update.todo_title
        # todo.description = todo_update.todo_description
        # todo.completed = todo_update.is_completed
class user_create(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: str = Field(..., max_length=100,pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    password: str = Field(..., min_length=6, max_length=100)
    created_at: str 
    # "= Field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))"

class standardresponse(BaseModel):
    message: str=""
    data: list 
    status: str = ""

class login_user(BaseModel):
    username: str
    email: str = Field(..., max_length=100,pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$')
    password: str
