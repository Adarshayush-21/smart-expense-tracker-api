from tests.conftest import client


def test_filter_expenses():
    response = client.get("/expenses/category/Education")

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)