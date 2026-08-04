"""
Service layer for Task business logic.
"""

from typing import Optional

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from models import Task
from repositories import tasks_repository


def list_tasks(db: Session) -> list[Task]:
    """Return all tasks."""
    return tasks_repository.get_all(db)


def get_task(db: Session, task_id: int) -> Task:
    """Return a single task or raise 404."""
    task = tasks_repository.get_by_id(db, task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    return task


def create_task(db: Session, title: str) -> Task:
    """Validate and create a new task."""
    if not title or not title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Title is required",
        )
    return tasks_repository.create(db, title.strip())


def update_task(
    db: Session,
    task_id: int,
    title: str,
    completed: bool,
) -> Task:
    """Locate and update a task, or raise 404."""
    task = tasks_repository.get_by_id(db, task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    return tasks_repository.update(db, task, title, completed)


def delete_task(db: Session, task_id: int) -> int:
    """Delete a task by id and return the deleted id, or raise 404."""
    task = tasks_repository.get_by_id(db, task_id)
    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found",
        )
    tasks_repository.delete(db, task)
    return task_id
