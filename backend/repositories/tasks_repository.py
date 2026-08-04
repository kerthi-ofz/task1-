"""
Repository for Task CRUD operations against the ``public.tasks`` table.
"""

from typing import Optional

from sqlalchemy.orm import Session

from models import Task


def get_all(db: Session) -> list[Task]:
    """Return every task ordered by ``id`` ascending."""
    return db.query(Task).order_by(Task.id.asc()).all()


def get_by_id(db: Session, task_id: int) -> Optional[Task]:
    """Return a single task by primary key, or ``None``."""
    return db.query(Task).filter(Task.id == task_id).first()


def create(db: Session, title: str) -> Task:
    """Insert a new task and return the persisted row."""
    task = Task(title=title)
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def update(
    db: Session,
    task: Task,
    title: str,
    completed: bool,
) -> Task:
    """Update a task's title and completed flag, then return it."""
    task.title = title
    task.completed = completed
    db.commit()
    db.refresh(task)
    return task


def delete(db: Session, task: Task) -> None:
    """Delete a task row."""
    db.delete(task)
    db.commit()
