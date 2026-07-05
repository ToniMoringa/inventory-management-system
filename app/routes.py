from flask import Blueprint, jsonify, request
from .data import inventory, next_id
from .services import fetch_product

inventory_bp = Blueprint("inventory", __name__)


@inventory_bp.route("/inventory", methods=["GET"])
def get_all_items():
    return jsonify(inventory), 200


@inventory_bp.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item), 200


@inventory_bp.route("/inventory", methods=["POST"])
def add_item():
    global next_id
    data = request.get_json()
    if not data or "barcode" not in data:
        return jsonify({"error": "Barcode is required"}), 400

    external_data = fetch_product(data["barcode"])
    new_item = {
        "id": next_id,
        "barcode": data["barcode"],
        "product_name": data.get("product_name", external_data["product_name"] if external_data else "Unknown"),
        "brands": data.get("brands", external_data["brands"] if external_data else "Unknown"),
        "ingredients_text": data.get("ingredients_text", external_data["ingredients_text"] if external_data else ""),
        "stock": data.get("stock", 0),
        "price": data.get("price", 0.0),
    }
    inventory.append(new_item)
    next_id += 1
    return jsonify(new_item), 201


@inventory_bp.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json()
    for key in ["product_name", "brands", "ingredients_text", "stock", "price"]:
        if key in data:
            item[key] = data[key]
    return jsonify(item), 200


@inventory_bp.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    global inventory
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    inventory = [i for i in inventory if i["id"] != item_id]
    return jsonify({"message": "Item deleted"}), 200


@inventory_bp.route("/fetch-product/<barcode>", methods=["GET"])
def get_external_product(barcode):
    product = fetch_product(barcode)
    if not product:
        return jsonify({"error": "Product not found or API error"}), 404
    return jsonify(product), 200