from tests.conftest import client


def test_delete_invalid_expense():
    response = client.delete("/expenses/invalid-id")

    assert response.status_code == 200

    data = response.json()

    assert data["message"] == "Expense not found."