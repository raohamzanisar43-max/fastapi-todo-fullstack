"""
FastAPI application for the Todo List backend.
"""
from typing import List, Optional

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from config import settings
from crud import TaskCreate, TaskResponse, TaskUpdate, task_crud
from database import create_tables, get_db, test_connection

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=settings.APP_DESCRIPTION,
)


# CORS configuration
allowed_origins = settings.ALLOWED_ORIGINS or ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup() -> None:
    """
    Application startup hook.
    Verifies database connectivity and ensures tables exist.
    """
    print("Starting Todo List API...")
    db_ok = test_connection()
    if not db_ok:
        # Do not crash the app, but log so the user can see it in the console.
        print(
            "WARNING: Database connection failed during startup. "
            "Check your DATABASE_URL in the .env file."
        )
    else:
        print("Database connection OK. Ensuring tables exist...")
        create_tables()


@app.get("/", summary="API information")
def read_root() -> dict:
    """
    Basic API information and useful links.
    """
    return {
        "app_name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": settings.APP_DESCRIPTION,
        "endpoints": {
            "tasks": "/tasks",
            "task_detail": "/tasks/{task_id}",
            "statistics": "/tasks/statistics",
            "delete_completed": "/tasks/completed",
        },
    }


@app.get("/health", summary="Health check")
def health_check() -> dict:
    """
    Simple health check endpoint.
    """
    db_ok = test_connection()
    return {"status": "ok" if db_ok else "degraded", "database": db_ok}


@app.get(
    "/tasks",
    response_model=List[TaskResponse],
    summary="List tasks",
)
def list_tasks(
    status_filter: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
) -> List[TaskResponse]:
    """
    List tasks with optional status filter.
    - status_filter: "all" (default), "pending", or "completed"
    """
    if status_filter in (None, "", "all"):
        tasks = task_crud.get_tasks(db, skip=skip, limit=limit)
    elif status_filter == "completed":
        tasks = task_crud.get_tasks_by_status(db, completed=True, skip=skip, limit=limit)
    elif status_filter == "pending":
        tasks = task_crud.get_tasks_by_status(
            db, completed=False, skip=skip, limit=limit
        )
    else:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid status_filter. Use 'all', 'pending', or 'completed'.",
        )
    return tasks


@app.get(
    "/tasks/statistics",
    summary="Task statistics",
)
def task_statistics(db: Session = Depends(get_db)) -> dict:
    return task_crud.get_task_statistics(db)


@app.get(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    summary="Get single task",
)
def get_task(task_id: str, db: Session = Depends(get_db)) -> TaskResponse:
    task = task_crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return task


@app.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create task",
)
def create_task(task_in: TaskCreate, db: Session = Depends(get_db)) -> TaskResponse:
    return task_crud.create_task(db, task_in)


@app.put(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    summary="Update task",
)
def update_task(
    task_id: str,
    task_update: TaskUpdate,
    db: Session = Depends(get_db),
) -> TaskResponse:
    updated = task_crud.update_task(db, task_id, task_update)
    if not updated:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return updated


@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete task",
)
def delete_task(task_id: str, db: Session = Depends(get_db)) -> None:
    deleted = task_crud.delete_task(db, task_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")


@app.delete(
    "/tasks/completed",
    summary="Delete all completed tasks",
)
def delete_completed_tasks(db: Session = Depends(get_db)) -> dict:
    deleted_count = task_crud.delete_completed_tasks(db)
    return {"deleted": deleted_count}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
    )

