"""
API routes for Task CRUD operations.

Endpoints
---------
GET    /api/tasks       – list all tasks
POST   /api/tasks       – create a task
PUT    /api/tasks/{id}  – update a task
DELETE /api/tasks/{id}  – delete a task
"""

import logging
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.orm import Session

from db import get_db
from services import tasks_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])


# ---------------------------------------------------------------------------
# Pydantic schemas
# ---------------------------------------------------------------------------
class TaskCreate(BaseModel):
    title: str


class TaskUpdate(BaseModel):
    title: str
    completed: bool


class TaskResponse(BaseModel):
    id: int
    title: str
    completed: bool

    model_config = {"from_attributes": True}


class TaskDeleteResponse(BaseModel):
    message: str
    id: int


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------
@router.get("", response_model=list[TaskResponse])
def list_tasks(db: Session = Depends(get_db)):
    """Return all tasks ordered by id."""
    try:
        return tasks_service.list_tasks(db)
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error fetching tasks")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to fetch tasks",
        ) from exc


@router.post("", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(body: TaskCreate, db: Session = Depends(get_db)):
    """Create a new task."""
    try:
        return tasks_service.create_task(db, body.title)
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error creating task")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create task",
        ) from exc


@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, body: TaskUpdate, db: Session = Depends(get_db)):
    """Update a task's title and completed status."""
    try:
        return tasks_service.update_task(db, task_id, body.title, body.completed)
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error updating task")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to update task",
        ) from exc


@router.delete("/{task_id}", response_model=TaskDeleteResponse)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Delete a task by id."""
    try:
        deleted_id = tasks_service.delete_task(db, task_id)
        return {"message": "Task deleted", "id": deleted_id}
    except HTTPException:
        raise
    except Exception as exc:
        logger.exception("Error deleting task")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to delete task",
        ) from exc
