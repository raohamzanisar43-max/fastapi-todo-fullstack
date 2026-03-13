"""
CRUD operations for the Todo List application
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import desc
from models import Task
from pydantic import BaseModel
from datetime import datetime

# Pydantic schemas
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

class TaskResponse(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# CRUD operations
class TaskCRUD:
    """
    CRUD operations for Task model
    """
    
    @staticmethod
    def get_task(db: Session, task_id: str) -> Optional[Task]:
        """
        Get a single task by ID
        """
        return db.query(Task).filter(Task.id == task_id).first()
    
    @staticmethod
    def get_tasks(db: Session, skip: int = 0, limit: int = 100) -> List[Task]:
        """
        Get multiple tasks with pagination
        """
        return db.query(Task).order_by(desc(Task.created_at)).offset(skip).limit(limit).all()
    
    @staticmethod
    def get_tasks_by_status(db: Session, completed: bool, skip: int = 0, limit: int = 100) -> List[Task]:
        """
        Get tasks by completion status
        """
        return db.query(Task).filter(Task.completed == completed).order_by(desc(Task.created_at)).offset(skip).limit(limit).all()
    
    @staticmethod
    def create_task(db: Session, task: TaskCreate) -> Task:
        """
        Create a new task
        """
        db_task = Task(
            title=task.title,
            description=task.description,
            completed=task.completed
        )
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        return db_task
    
    @staticmethod
    def update_task(db: Session, task_id: str, task_update: TaskUpdate) -> Optional[Task]:
        """
        Update an existing task
        """
        db_task = db.query(Task).filter(Task.id == task_id).first()
        if db_task:
            update_data = task_update.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(db_task, field, value)
            db.commit()
            db.refresh(db_task)
        return db_task
    
    @staticmethod
    def delete_task(db: Session, task_id: str) -> bool:
        """
        Delete a task
        """
        db_task = db.query(Task).filter(Task.id == task_id).first()
        if db_task:
            db.delete(db_task)
            db.commit()
            return True
        return False
    
    @staticmethod
    def get_task_statistics(db: Session) -> dict:
        """
        Get task statistics
        """
        total = db.query(Task).count()
        completed = db.query(Task).filter(Task.completed == True).count()
        pending = total - completed
        
        return {
            "total": total,
            "completed": completed,
            "pending": pending
        }
    
    @staticmethod
    def delete_completed_tasks(db: Session) -> int:
        """
        Delete all completed tasks
        """
        deleted_count = db.query(Task).filter(Task.completed == True).delete()
        db.commit()
        return deleted_count

# Create a singleton instance
task_crud = TaskCRUD()
