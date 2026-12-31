import re

from fastapi.testclient import TestClient

from app.config import Settings
from app.main import create_app


def test_health_endpoint_returns_status_and_version() -> None:
    with TestClient(create_app(Settings(app_env="test"))) as client:
        response = client.get("/api/health")

    assert response.status_code == 200
    data = response.json()
    assert data == {"status": "ok", "version": data["version"]}
    assert re.fullmatch(r"\d+\.\d+\.\d+", data["version"])


def test_production_serves_health_without_api_docs() -> None:
    with TestClient(create_app(Settings(app_env="production"))) as client:
        assert client.get("/api/health").status_code == 200
        assert client.get("/api/docs").status_code == 404
        assert client.get("/api/openapi.json").status_code == 404
