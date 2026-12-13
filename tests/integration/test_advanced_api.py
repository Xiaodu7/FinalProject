"""Integration tests for advanced calculation API endpoints."""

import uuid

import pytest
from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def advanced_client():
    username = "user" + uuid.uuid4().hex[:10]
    password = "SecurePass123!"

    with TestClient(app) as client:
        registration = client.post(
            "/auth/register",
            json={
                "first_name": "Test",
                "last_name": "Student",
                "username": username,
                "email": f"{username}@example.com",
                "password": password,
                "confirm_password": password,
            },
        )
        assert registration.status_code in (200, 201), registration.text

        login = client.post(
            "/auth/login",
            json={"username": username, "password": password},
        )
        assert login.status_code == 200, login.text

        token = login.json()["access_token"]
        client.headers.update({"Authorization": f"Bearer {token}"})

        yield client


@pytest.mark.parametrize(
    "operation,inputs,expected,updated,new_result",
    [
        ("exponentiation", [2, 3], 8, [3, 3], 27),
        ("modulus", [10, 3], 1, [17, 5], 2),
    ],
)
def test_advanced_bread(
    advanced_client, operation, inputs, expected, updated, new_result
):
    client = advanced_client

    response = client.post(
        "/calculations",
        json={"type": operation, "inputs": inputs},
    )
    assert response.status_code in (200, 201), response.text

    data = response.json()
    assert data["result"] == pytest.approx(expected)
    calc_id = data["id"]

    browse = client.get("/calculations")
    assert browse.status_code == 200
    assert any(item["id"] == calc_id for item in browse.json())

    read = client.get(f"/calculations/{calc_id}")
    assert read.status_code == 200
    assert read.json()["type"] == operation

    edit = client.put(
        f"/calculations/{calc_id}",
        json={"inputs": updated},
    )
    assert edit.status_code == 200, edit.text
    assert edit.json()["result"] == pytest.approx(new_result)

    invalid = client.put(
        f"/calculations/{calc_id}",
        json={"inputs": [1, 2, 3]},
    )
    assert invalid.status_code in (400, 422)

    saved = client.get(f"/calculations/{calc_id}")
    assert saved.json()["result"] == pytest.approx(new_result)

    delete = client.delete(f"/calculations/{calc_id}")
    assert delete.status_code in (200, 204)

    missing = client.get(f"/calculations/{calc_id}")
    assert missing.status_code == 404


@pytest.mark.parametrize(
    "operation,inputs",
    [
        ("modulus", [5, 0]),
        ("modulus", [1, 2, 3]),
        ("exponentiation", [2, 3, 4]),
        ("exponentiation", [0, -1]),
    ],
)
def test_invalid_advanced_api(advanced_client, operation, inputs):
    response = advanced_client.post(
        "/calculations",
        json={"type": operation, "inputs": inputs},
    )
    assert response.status_code in (400, 422)


def test_advanced_requires_login():
    with TestClient(app) as client:
        response = client.post(
            "/calculations",
            json={"type": "modulus", "inputs": [10, 3]},
        )
        assert response.status_code in (401, 403)
