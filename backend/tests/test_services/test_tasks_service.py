"""
Unit tests for the tasks service layer.
"""

import pytest
from fastapi import HTTPException

from models import Task
from services import tasks_service


class TestCreateTask:
    def test_creates_successfully(self, db_session):
        task = tasks_service.create_task(db_session, "My task")
        assert task.title == "My task"
        assert task.completed is False

    def test_empty_title_raises_400(self, db_session):
        with pytest.raises(HTTPException) as exc_info:
            tasks_service.create_task(db_session, "   ")
        assert exc_info.value.status_code == 400

    def test_none_title_raises_400(self, db_session):
        with pytest.raises(HTTPException) as exc_info:
            tasks_service.create_task(db_session, "")
        assert exc_info.value.status_code == 400


class TestGetTask:
    def test_found(self, db_session):
        created = tasks_service.create_task(db_session, "Find me")
        found = tasks_service.get_task(db_session, created.id)
        assert found.title == "Find me"

    def test_not_found_raises_404(self, db_session):
        with pytest.raises(HTTPException) as exc_info:
            tasks_service.get_task(db_session, 99999)
        assert exc_info.value.status_code == 404


class TestUpdateTask:
    def test_success(self, db_session):
        created = tasks_service.create_task(db_session, "Before")
        updated = tasks_service.update_task(
            db_session, created.id, "After", True
        )
        assert updated.title == "After"
        assert updated.completed is True

    def test_not_found_raises_404(self, db_session):
        with pytest.raises(HTTPException) as exc_info:
            tasks_service.update_task(db_session, 99999, "X", False)
        assert exc_info.value.status_code == 404


class TestDeleteTask:
    def test_success(self, db_session):
        created = tasks_service.create_task(db_session, "Delete me")
        deleted_id = tasks_service.delete_task(db_session, created.id)
        assert deleted_id == created.id

        # Verify it no longer exists
        with pytest.raises(HTTPException) as exc_info:
            tasks_service.get_task(db_session, created.id)
        assert exc_info.value.status_code == 404

    def test_not_found_raises_404(self, db_session):
        with pytest.raises(HTTPException) as exc_info:
            tasks_service.delete_task(db_session, 99999)
        assert exc_info.value.status_code == 404
