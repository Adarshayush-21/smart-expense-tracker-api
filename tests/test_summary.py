from tests.conftest import client


def test_summary():
    response = client.get("/expenses/summary")

    assert response.status_code == 200

    data = response.json()

    assert "total_expenses" in data
    assert "total_amount" in data