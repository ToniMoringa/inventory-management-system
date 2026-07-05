import pytest
from app import create_app
from unittest.mock import patch


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_get_all_items(client):
    response = client.get("/inventory")
    assert response.status_code == 200
    assert isinstance(response.json, list)


def test_add_and_delete_item(client):
    new_item = {"product_name": "Test Soda", "stock": 10, "price": 1.99}
    post_resp = client.post("/inventory", json=new_item)
    assert post_resp.status_code == 201
    
    item_id = post_resp.json["id"]
    del_resp = client.delete(f"/inventory/{item_id}")
    assert del_resp.status_code == 200


def test_update_item(client):
    response = client.patch("/inventory/1", json={"stock": 99})
    assert response.status_code == 200
    assert response.json["stock"] == 99


@patch("app.routes.fetch_product_from_api")
def test_fetch_external_success(mock_fetch, client):
    mock_fetch.return_value = {
        "product_name": "Mocked Milk",
        "brands": "TestBrand",
        "ingredients_text": "Water",
        "barcode": "1234567890"
    }
    response = client.post("/inventory/fetch-external", json={"barcode": "1234567890"})
    assert response.status_code == 201
    assert response.json["product_name"] == "Mocked Milk"


@patch("app.routes.fetch_product_from_api")
def test_fetch_external_not_found(mock_fetch, client):
    mock_fetch.return_value = None
    response = client.post("/inventory/fetch-external", json={"barcode": "0000000000"})
    assert response.status_code == 404