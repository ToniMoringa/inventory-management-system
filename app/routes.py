from flask import Blueprint, jsonify, request
from .data import inventory, next_id
from .services import fetch_product_from_api

inventory_bp = Blueprint('inventory', __name__)

@inventory_bp.route('/inventory', methods=['GET'])
def get_all_items():
    return jsonify(inventory), 200

@inventory_bp.route('/inventory/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = next((i for i in inventory if i["id"] == item_id), None)
    if item:
        return jsonify(item), 200
    return jsonify({"error": "Item not found"}), 404

@inventory_bp.route('/inventory', methods=['POST'])
def add_item():
    global next_id
    data = request.get_json()
    if not data or "product_name" not in data:
        return jsonify({"error": "Missing product_name"}), 400
    
    new_item = {
        "id": next_id,
        "product_name": data["product_name"],
        "brands": data.get("brands", ""),
        "ingredients_text": data.get("ingredients_text", ""),
        "stock": data.get("stock", 0),
        "price": data.get("price", 0.0),
        "barcode": data.get("barcode", "")
    }
    inventory.append(new_item)
    next_id += 1
    return jsonify(new_item), 201

@inventory_bp.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_item(item_id):
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    
    data = request.get_json()
    for key in ["product_name", "brands", "stock", "price"]:
        if key in data:
            item[key] = data[key]
            
    return jsonify(item), 200

@inventory_bp.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    global inventory
    item = next((i for i in inventory if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    
    inventory = [i for i in inventory if i["id"] != item_id]
    return jsonify({"message": "Item deleted"}), 200

@inventory_bp.route('/inventory/fetch-external', methods=['POST'])
def fetch_and_add_external():
    data = request.get_json()
    barcode = data.get("barcode")
    if not barcode:
        return jsonify({"error": "Barcode required"}), 400
    
    product_data = fetch_product_from_api(barcode)
    if product_data:
        global next_id
        new_item = {
            "id": next_id,
            "stock": 0,
            "price": 0.0,
            **product_data
        }
        inventory.append(new_item)
        next_id += 1
        return jsonify(new_item), 201
    
    return jsonify({"error": "Product not found in external API"}), 404