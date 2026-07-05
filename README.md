# Inventory Management System

A Flask-based REST API with a CLI frontend for managing retail inventory. Integrates with the OpenFoodFacts API to fetch real-time product details.

## Setup

1. Clone repository and navigate to project folder
2. Create virtual environment: `python -m venv venv && source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run Flask API: `flask --app app run --debug`

## CLI Commands

``bash
# View all inventory items
python cli.py list

# Add new item (name is required positional argument)
python cli.py add "Organic Honey" --stock 25 --price 8.99

# Update item stock or price (use ID from list output)
python cli.py update 1 --stock 30

# Delete item by ID
python cli.py delete 2

# Fetch product from OpenFoodFacts by barcode
python cli.py fetch 3017620422003

```bash
python cli.py list-items
python cli.py add-item "Organic Honey" --brand "Nature's" --stock 25 --price 8.99
python cli.py update-item 1 --stock 30
python cli.py delete-item 2
python cli.py fetch-external 3017620422003
```
