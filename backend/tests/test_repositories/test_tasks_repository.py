"""
Repository-level tests for tasks CRUD operations.
"""

from repositories import tasks_repository


class TestTasksRepository:
    def test_get_all_empty(self, db_session):
        result = tasks_repository.get_all(db_session)
        assert result == []

    def test_create_and_get_all(self, db_session):
        tasks_repository.create(db_session, "First")
        tasks_repository.create(db_session, "Second")
        result = tasks_repository.get_all(db_session)
        assert len(result) == 2
        assert result[0].title == "First"

    def test_get_by_id_found(self, db_session):
        task = tasks_repository.create(db_session, "Find me")
        found = tasks_repository.get_by_id(db_session, task.id)
        assert found is not None
        assert found.title == "Find me"

    def test_get_by_id_not_found(self, db_session):
        result = tasks_repository.get_by_id(db_session, 99999)
        assert result is None

    def test_update(self, db_session):
        task = tasks_repository.create(db_session, "Before")
        updated = tasks_repository.update(db_session, task, "After", True)
        assert updated.title == "After"
        assert updated.completed is True

    def test_delete(self, db_session):
        task = tasks_repository.create(db_session, "To delete")
        tasks_repository.delete(db_session, task)
        assert tasks_repository.get_by_id(db_session, task.id) is None

    def test_create_sets_default_completed(self, db_session):
        task = tasks_repository.create(db_session, "Defaults")
        assert task.completed is False
