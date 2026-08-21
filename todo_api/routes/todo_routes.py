from fastapi import FastAPI,Depends,HTTPException,APIRouter
from sqlalchemy.orm import Session
from models.todos_model import Todos
from config.database import engine, get_db
from validations.validations import standardresponse, TodoCreate
from utilis.auth_utilis import verify_token, verify_api_key

todo_router = APIRouter()
@todo_router.post("/todos")
def create_todo(todo: TodoCreate,user=Depends(verify_token), db: Session=Depends(get_db)):
    try:
        user_id = user.get("user_id")
        db_todo = Todos(title=todo.todo_title, description=todo.todo_description,
                        completed=todo.is_completed, user_id=user_id)
        db.add(db_todo)
        db.commit()
        db.refresh(db_todo)
        return {"message": "Todo created successfully", 
                "data": db_todo,
                "status": "success"}

    except Exception as e:
        return {"message": "Error creating todo",
                "data": str(e),
                "status": "error"}
@todo_router.get ("/")
def get_todos(user=Depends(verify_token), db: Session=Depends(get_db)):
    try:
        todos = db.query(Todos).all()
        if not todos:
           raise HTTPException(status_code=404, detail="No todos found")
        return {"message": "Todos retrieved successfully", 
            "data": todos,
            "status": "success"}
    except Exception as e:
        return {"message": "Error retrieving todos",
                "data": str(e),
                "status": "error"}

@todo_router.get("/{todo_id}")
def get_todo(todo_id: int,user=Depends(verify_token), db: Session = Depends(get_db)):
    try:
        todo = db.query(Todos).filter(Todos.id == todo_id).first()
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")
        return {
            "data": todo,
            "message": "Todo fetched successfully",
            "status": "success"
        }
    except Exception as e:
        print('An exception occurred')
        print(e)
        return {
            "message": str(e),
            "status": "error",
            "data": None
        }


@todo_router.put("/{todo_id}")
def update_todo(todo_id: int, todo_update: TodoCreate, user=Depends(verify_token), db: Session = Depends(get_db)):
    try: 

        todo = db.query(Todos).filter(Todos.id == todo_id).first()
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        todo.title = todo_update.todo_title
        todo.description = todo_update.todo_description
        todo.completed = todo_update.is_completed
        db.commit()
        db.refresh(todo)
        return {
            "data": todo,
            "message": "Todo updated successfully",
            "status": "success"
        }
    except Exception as e:
        print('An exception occurred')
        print(e)
        return {
            "message": str(e),
            "status": "error",
            "data": None
        }


@todo_router.delete("/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    try:
        todo = db.query(Todos).filter(Todos.id == todo_id).first()
        if not todo:
            raise HTTPException(status_code=404, detail="Todo not found")

        db.delete(todo)
        db.commit()
        return {
            "message": "Todo deleted",
            "status": "success"
        }
    except Exception as e:
        print('An exception occurred')
        print(e)
        return {
            "message": str(e),
            "status": "error",
            "data": None
        }