
def test_create_repository(client):
    response = client.post(
        "/repositories/",
        json={
            "repository_name": "Pytest Project",
            "repository_url": "https://github.com/pytest-dev/pytest"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["message"] == "Repository saved successfully"
    assert data["repository_name"] == "Pytest Project"
    assert data["repository_url"] == "https://github.com/pytest-dev/pytest"
    assert data["repository_id"] > 0
    assert data["created_at"] is not None


def test_get_repositories(client):
    response = client.get("/repositories/")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)


def test_get_repository_by_id(client):
    create_response = client.post(
        "/repositories/",
        json={
            "repository_name": "FastAPI Test Project",
            "repository_url": "https://github.com/fastapi/fastapi"
        }
    )

    assert create_response.status_code == 201

    repository_id = create_response.json()["repository_id"]

    response = client.get(f"/repositories/{repository_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == repository_id
    assert data["repository_name"] == "FastAPI Test Project"


def test_update_repository(client):
    create_response = client.post(
        "/repositories/",
        json={
            "repository_name": "Original Project",
            "repository_url": "https://github.com/pallets/flask"
        }
    )

    assert create_response.status_code == 201

    repository_id = create_response.json()["repository_id"]

    update_response = client.put(
        f"/repositories/{repository_id}",
        json={
            "repository_name": "Updated Flask Project",
            "repository_url": "https://github.com/pallets/flask"
        }
    )

    assert update_response.status_code == 200

    data = update_response.json()

    assert data["message"] == "Repository updated successfully"
    assert data["repository_name"] == "Updated Flask Project"
    assert data["repository_id"] == repository_id


def test_delete_repository(client):
    create_response = client.post(
        "/repositories/",
        json={
            "repository_name": "Delete Test Project",
            "repository_url": "https://github.com/psf/requests"
        }
    )

    assert create_response.status_code == 201

    repository_id = create_response.json()["repository_id"]

    delete_response = client.delete(
        f"/repositories/{repository_id}"
    )

    assert delete_response.status_code == 200

    data = delete_response.json()

    assert data["message"] == "Repository deleted successfully"
    assert data["repository_id"] == repository_id

    # Verify that the repository no longer exists
    get_response = client.get(
        f"/repositories/{repository_id}"
    )

    assert get_response.status_code == 404