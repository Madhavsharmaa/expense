import json
import os
import pytest

from src.app import app, DATA_FILE


@pytest.fixture
def client():
    app.config["TESTING"] = True

    # Reset test data before every test
    with open(DATA_FILE, "w") as f:
        json.dump([], f)

    with app.test_client() as client:
        yield client


def sample_expense():
    return {
        "title": "Lunch",
        "amount": 250,
        "category": "Food",
        "date": "2026-07-31"
    }


def test_home(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Smart Expense Tracker API"


def test_add_expense(client):
    response = client.post("/expenses", json=sample_expense())

    assert response.status_code == 201

    data = response.get_json()

    assert data["message"] == "Expense added successfully"
    assert data["expense"]["title"] == "Lunch"


def test_get_all_expenses(client):
    client.post("/expenses", json=sample_expense())

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.get_json()) == 1


def test_filter_by_category(client):
    client.post("/expenses", json=sample_expense())

    client.post("/expenses", json={
        "title": "Uber",
        "amount": 400,
        "category": "Travel",
        "date": "2026-07-30"
    })

    response = client.get("/expenses?category=Food")

    data = response.get_json()

    assert response.status_code == 200
    assert len(data) == 1
    assert data[0]["category"] == "Food"


def test_total_expenses(client):
    client.post("/expenses", json=sample_expense())

    client.post("/expenses", json={
        "title": "Uber",
        "amount": 400,
        "category": "Travel",
        "date": "2026-07-30"
    })

    response = client.get("/expenses/total")

    data = response.get_json()

    assert response.status_code == 200
    assert data["overall"] == 650
    assert data["by_category"]["Food"] == 250
    assert data["by_category"]["Travel"] == 400


def test_delete_expense(client):
    response = client.post("/expenses", json=sample_expense())

    expense_id = response.get_json()["expense"]["id"]

    delete = client.delete(f"/expenses/{expense_id}")

    assert delete.status_code == 200
    assert delete.get_json()["message"] == "Expense deleted successfully"

    response = client.get("/expenses")
    assert len(response.get_json()) == 0


def test_delete_invalid_expense(client):
    response = client.delete("/expenses/invalid-id")

    assert response.status_code == 404
    assert response.get_json()["error"] == "Expense not found"


def test_invalid_amount(client):
    response = client.post("/expenses", json={
        "title": "Lunch",
        "amount": -10,
        "category": "Food",
        "date": "2026-07-31"
    })

    assert response.status_code == 400


def test_invalid_date(client):
    response = client.post("/expenses", json={
        "title": "Lunch",
        "amount": 200,
        "category": "Food",
        "date": "31-07-2026"
    })

    assert response.status_code == 400


def test_missing_field(client):
    response = client.post("/expenses", json={
        "title": "Lunch",
        "amount": 200,
        "date": "2026-07-31"
    })

    assert response.status_code == 400