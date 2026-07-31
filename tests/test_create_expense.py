from tests.conftest import client


def test_create_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Book",
            "amount": 500,
            "category": "Education",
            "date": "2026-07-31",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Book"
    assert data["amount"] == 500
    assert data["category"] == "Education"