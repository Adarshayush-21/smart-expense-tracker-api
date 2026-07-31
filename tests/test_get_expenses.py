from tests.conftest import client


def test_get_expenses():
    response = client.get("/expenses")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)