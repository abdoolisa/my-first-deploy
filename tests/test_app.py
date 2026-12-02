
from app import app


def test_homepage_loads():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Abdullahi" in response.data
    assert b"DevOps Engineer" in response.data


def test_health_endpoint():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_unknown_page_returns_404():
    client = app.test_client()

    response = client.get("/unknown-page")

    assert response.status_code == 404
