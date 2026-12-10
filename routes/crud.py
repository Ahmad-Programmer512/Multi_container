from fastapi import FastAPI, APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database.database import get_db
from database import database, models, schema

router = APIRouter(tags=["CRUD"])

@router.get("/todos")
def get_todos(db: Session = Depends(get_db)):
    todo = db.query(models.Todo).all()

    return {"data": todo}

@router.post("/todos")
def create_todo(todo: schema.Todo, db: Session = Depends(get_db)):
    
    new_todo = models.Todo(
        title=todo.title,
        description=todo.description,
        completed=todo.completed
    )

    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)

    return {"data": new_todo}   


@router.put("/todos/{id}")
def update_todo(id: int, todo: schema.Todo, db: Session = Depends(get_db)):
    
    todos = db.query(models.Todo).filter(models.Todo.id == id).first()

    if todos is None:
        raise HTTPException(404, f"Todo not found")

    todos.title = todo.title
    todos.description = todo.description
    todos.completed = todo.completed

    db.commit()
    db.refresh(todos)

    return {"message": "updated successfully"}

@router.delete("/todos/{id}")
def delete_todo(id: int, db: Session = Depends(get_db)):
    
    todos = db.query(models.Todo).filter(models.Todo.id == id).first()

    if todos is None:
        raise HTTPException(404, f"Todo not found")

    db.delete(todos)
    db.commit()

    return {"message": "deleted successfully"}