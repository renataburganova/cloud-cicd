import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app


@pytest.fixture()
def client():
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_index_returns_project_information(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_json()["project"] == "cloud-cicd-demo"


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("path", "expected"),
    [
        ("/add/7/3", 10),
        ("/subtract/7/3", 4),
        ("/multiply/7/3", 21),
        ("/divide/8/2", 4.0),
    ],
)
def test_math_operations(client, path, expected):
    response = client.get(path)
    assert response.status_code == 200
    assert response.get_json()["result"] == expected


def test_division_by_zero_returns_bad_request(client):
    response = client.get("/divide/10/0")
    assert response.status_code == 400
    assert response.get_json()["error"] == "Division by zero is not allowed"
