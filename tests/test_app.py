
import json

import pytest

from app import create_app


@pytest.fixture()
def client(tmp_path, monkeypatch):
    source_file = "data/dudu.json"
    test_data_file = tmp_path / "dudu.json"

    with open(source_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    test_data_file.write_text(
        json.dumps(data, indent=2),
        encoding="utf-8",
    )

    monkeypatch.setenv("DUDU_DATA_FILE", str(test_data_file))

    app = create_app()
    app.config.update(TESTING=True)

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json() == {
        "message": "Dudu Mbali pest control API",
        "docs": "/api/docs",
    }


def test_sites_requires_authentication(client):
    response = client.get("/api/sites")

    assert response.status_code == 401
    assert response.get_json() == {
        "detail": "authentication required"
    }


def test_visits_requires_authentication(client):
    response = client.get("/api/sites/1/visits")

    assert response.status_code == 401
    assert response.get_json() == {
        "detail": "authentication required"
    }
