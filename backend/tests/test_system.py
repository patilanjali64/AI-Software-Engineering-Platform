from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_system_info():
    response = client.get("/system/info")

    assert response.status_code == 200

    data = response.json()

    assert data["application"] == "AI Software Engineering Platform"
    assert data["version"] == "1.0.0"
    assert data["status"] == "Running"