from fastapi import APIRouter, Depends, HTTPException, status, Body
from sqlalchemy.orm import Session
from uuid import UUID
from datetime import datetime
from src.database import get_db
from src.models.task import Task
from src.models.user import User
from src.permission import get_current_user  # Using your permission system

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)

# --- Create Task (existing) ---
@router.post("/create-task")
def create_task(
    title: str,
    description: str = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if current_user.role not in ["admin", "user"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to create tasks."
        )
    
    new_task = Task(
    title=title,
    description=description,
    user_id=current_user.id   # Use actual column name
)

    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    
    return {
        "message": "Task created successfully",
        "task": {
            "id": new_task.id,
            "title": new_task.title,
            "description": new_task.description,
            "assigned_to_user_id": new_task.assigned_to_user_id
        }
    }



# --- Read Task by ID ---
@router.get("/read{task_id}")
def read_task(task_id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if current_user.role != "admin" and task.assigned_to_user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    return task

# --- Update Task ---
@router.put("/update{task_id}")
def update_task(
    task_id: UUID,
    title: str = Body(None),
    description: str = Body(None),
    status: str = Body(None),
    assigned_to_user_id: UUID = Body(None),
    assigned_to_role_id: UUID = Body(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if current_user.role != "admin" and task.assigned_to_user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    if title:
        task.title = title
    if description:
        task.description = description
    if status:
        task.status = status
    if assigned_to_user_id and current_user.role == "admin":
        task.assigned_to_user_id = assigned_to_user_id
    if assigned_to_role_id and current_user.role == "admin":
        task.assigned_to_role_id = assigned_to_role_id
    
    task.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(task)
    return task

# --- Delete Task ---
@router.delete("/delete{task_id}", status_code=204)
def delete_task(task_id: UUID, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    if current_user.role != "admin" and task.assigned_to_user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Access denied")
    
    db.delete(task)
    db.commit()
    return {"detail": "Task deleted successfully"}
