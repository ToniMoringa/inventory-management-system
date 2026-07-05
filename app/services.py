import requests


def fetch_product(barcode: str) -> dict | None:
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        if data.get("status") == 1:
            product = data["product"]
            return {
                "barcode": barcode,
                "product_name": product.get("product_name", "Unknown"),
                "brands": product.get("brands", "Unknown"),
                "ingredients_text": product.get("ingredients_text", ""),
            }
    except requests.RequestException:
        return None
    return None