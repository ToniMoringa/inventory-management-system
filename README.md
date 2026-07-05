# Inventory Management System

A Flask-based REST API with a CLI frontend for managing retail inventory. Integrates with the OpenFoodFacts API to fetch real-time product details.

## Setup

1. Clone repository and navigate to project folder
2. Create virtual environment: `python -m venv venv && source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run Flask API: `flask --app app run --debug`

## CLI Commands

Ensure Flask API is running before using CLI.

```bash
python cli.py list-items
python cli.py add-item "Organic Honey" --brand "Nature's" --stock 25 --price 8.99
python cli.py update-item 1 --stock 30
python cli.py delete-item 2
python cli.py fetch-external 3017620422003
```
