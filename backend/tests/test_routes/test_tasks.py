"""
API tests for the /api/tasks endpoints.
"""


class TestListTasks:
    """GET /api/tasks"""

    def test_empty_list(self, client):
        resp = client.get("/api/tasks")
        assert resp.status_code == 200
        assert resp.json() == []

    def test_returns_created_tasks(self, client):
        client.post("/api/tasks", json={"title": "Task A"})
        client.post("/api/tasks", json={"title": "Task B"})
        resp = client.get("/api/tasks")
        assert resp.status_code == 200
        data = resp.json()
        assert len(data) == 2
        assert data[0]["title"] == "Task A"
        assert data[1]["title"] == "Task B"


class TestCreateTask:
    """POST /api/tasks"""

    def test_success(self, client):
        resp = client.post("/api/tasks", json={"title": "Buy milk"})
        assert resp.status_code == 201
        body = resp.json()
        assert body["title"] == "Buy milk"
        assert body["completed"] is False
        assert "id" in body

    def test_missing_title_field(self, client):
        resp = client.post("/api/tasks", json={})
        assert resp.status_code == 422  # Pydantic validation

    def test_empty_title(self, client):
        resp = client.post("/api/tasks", json={"title": "   "})
        assert resp.status_code == 400


class TestUpdateTask:
    """PUT /api/tasks/{id}"""

    def test_success(self, client):
        create = client.post("/api/tasks", json={"title": "Original"})
        task_id = create.json()["id"]

        resp = client.put(
            f"/api/tasks/{task_id}",
            json={"title": "Updated", "completed": True},
        )
        assert resp.status_code == 200
        body = resp.json()
        assert body["title"] == "Updated"
        assert body["completed"] is True

    def test_not_found(self, client):
        resp = client.put(
            "/api/tasks/9999",
            json={"title": "Ghost", "completed": False},
        )
        assert resp.status_code == 404

    def test_missing_fields(self, client):
        create = client.post("/api/tasks", json={"title": "Test"})
        task_id = create.json()["id"]
        resp = client.put(f"/api/tasks/{task_id}", json={"title": "Only title"})
        assert resp.status_code == 422  # missing 'completed'


class TestDeleteTask:
    """DELETE /api/tasks/{id}"""

    def test_success(self, client):
        create = client.post("/api/tasks", json={"title": "To delete"})
        task_id = create.json()["id"]

        resp = client.delete(f"/api/tasks/{task_id}")
        assert resp.status_code == 200
        body = resp.json()
        assert body["message"] == "Task deleted"
        assert body["id"] == task_id

        # Verify it's gone
        get_resp = client.get("/api/tasks")
        assert len(get_resp.json()) == 0

    def test_not_found(self, client):
        resp = client.delete("/api/tasks/9999")
        assert resp.status_code == 404
