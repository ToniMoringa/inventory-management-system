from app.services import fetch_product_from_api
from unittest.mock import patch, Mock


@patch("app.services.requests.get")
def test_fetch_product_success(mock_get):
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "status": 1,
        "product": {"product_name": "Almond Milk", "brands": "Silk"}
    }
    mock_get.return_value = mock_response
    
    result = fetch_product_from_api("123456")
    assert result is not None
    assert result["product_name"] == "Almond Milk"


@patch("app.services.requests.get")
def test_fetch_product_failure(mock_get):
    mock_get.side_effect = Exception("Connection Error")
    result = fetch_product_from_api("bad-barcode")
    assert result is None