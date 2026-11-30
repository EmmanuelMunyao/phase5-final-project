import json

import pytest

from app import create_app


@pytest.fixture()
def client(tmp_path, monkeypatch):
    source_file = "data/stalls.json"
    test_data_file = tmp_path / "stalls.json"

    with open(source_file, "r", encoding="utf-8") as file:
        data = json.load(file)

    test_data_file.write_text(
        json.dumps(data, indent=2),
        encoding="utf-8",
    )

    monkeypatch.setenv("STALLS_DATA_FILE", str(test_data_file))

    app = create_app()
    app.config.update(TESTING=True)

    with app.test_client() as client:
        yield client


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json() == {
        "message": "Soko Karatina API is running"
    }


def test_list_stalls(client):
    response = client.get("/stalls")

    assert response.status_code == 200
    assert isinstance(response.get_json(), list)


def test_create_stall(client):
    response = client.post(
        "/stalls",
        json={
            "name": "Fresh Produce",
            "owner": "Brian Mwangi",
            "location": "Karatina Market",
        },
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["name"] == "Fresh Produce"
    assert data["owner"] == "Brian Mwangi"
    assert data["location"] == "Karatina Market"
    assert "id" in data


def test_create_stall_rejects_invalid_data(client):
    response = client.post(
        "/stalls",
        json={
            "name": "",
            "owner": "A",
            "location": "K",
        },
    )

    assert response.status_code == 400


def test_create_stall_rejects_unknown_fields(client):
    response = client.post(
        "/stalls",
        json={
            "name": "Fresh Produce",
            "owner": "Brian Mwangi",
            "location": "Karatina Market",
            "unknown": "not allowed",
        },
    )

    assert response.status_code == 400