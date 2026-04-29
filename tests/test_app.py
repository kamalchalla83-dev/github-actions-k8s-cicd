from app.main import app


def test_health_endpoint_returns_healthy_status():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "healthy"


def test_root_endpoint_returns_service_metadata():
    client = app.test_client()

    response = client.get("/")
    body = response.get_json()

    assert response.status_code == 200
    assert body["service"] == "devops-demo-api"
    assert body["status"] == "running"
