from fastapi import APIRouter
from schemas.todo import TodoItem

router = APIRouter()
todos = {1: "도커 복습하기"}

@router.get("/todos")
def get_todos():
    

@router.post("/todos")
def add_todo(item: TodoItem):
   


@router.put("/todos/{todo_id}")
def update_todo(todo_id: int, item: TodoItem):
    


@router.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    


