from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from uuid import uuid4

app = FastAPI(title="Todo API", version="1.0.0")

class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None

class Todo(BaseModel):
    id: str
    title: str
    description: Optional[str] = None

todos_db = {}

@app.get("/")
async def hello_world():
    return {"message": "Hello World"}

@app.post("/todos", response_model=Todo, status_code=201)
async def create_todo(todo: TodoCreate):
    todo_id = str(uuid4())
    new_todo = Todo(
        id=todo_id,
        title=todo.title,
        description=todo.description
    )
    todos_db[todo_id] = new_todo
    return new_todo

@app.get("/todos", response_model=List[Todo])
async def get_all_todos():
    return list(todos_db.values())

@app.get("/todos/{todo_id}", response_model=Todo)
async def get_todo(todo_id: str):
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todos_db[todo_id]

@app.put("/todos/{todo_id}", response_model=Todo)
async def update_todo(todo_id: str, todo_update: TodoUpdate):
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    update_data = todo_update.model_dump(exclude_unset=True)
    
    if not update_data:
        raise HTTPException(status_code=400, detail="At least one field must be provided for update")
    
    existing_todo = todos_db[todo_id]
    updated_todo = existing_todo.model_copy(update=update_data)
    todos_db[todo_id] = updated_todo
    return updated_todo

@app.delete("/todos/{todo_id}", status_code=204)
async def delete_todo(todo_id: str):
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    del todos_db[todo_id]
    return None
