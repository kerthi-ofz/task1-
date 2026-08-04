"""
API tests for the /api/enquiries endpoint.
"""


class TestCreateEnquiry:
    """POST /api/enquiries"""

    def test_success_full_payload(self, client):
        payload = {
            "name": "Jane Doe",
            "email": "jane@example.com",
            "phone": "9876543210",
            "mode": "online",
            "notes": "Interested in AI course",
            "target": "AI & ML",
            "profession": "Student",
        }
        resp = client.post("/api/enquiries", json=payload)
        assert resp.status_code == 200
        body = resp.json()
        assert body["message"] == "Enquiry received and saved"
        assert body["data"]["name"] == "Jane Doe"
        assert body["data"]["email"] == "jane@example.com"
        assert "id" in body["data"]

    def test_success_minimal_payload(self, client):
        payload = {"name": "John", "email": "john@test.com"}
        resp = client.post("/api/enquiries", json=payload)
        assert resp.status_code == 200
        body = resp.json()
        assert body["data"]["phone"] is None

    def test_missing_name(self, client):
        resp = client.post("/api/enquiries", json={"email": "a@b.com"})
        assert resp.status_code == 422

    def test_missing_email(self, client):
        resp = client.post("/api/enquiries", json={"name": "Test"})
        assert resp.status_code == 422

    def test_empty_body(self, client):
        resp = client.post("/api/enquiries", json={})
        assert resp.status_code == 422
