from fastapi import FastAPI
from routes import todo_routes,user_routes
app = FastAPI()

app = FastAPI()
app.include_router(todo_routes.todo_router, prefix="/todos")
app.include_router(user_routes.user_router, prefix="/users")

