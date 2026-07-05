import typer
import requests

app = typer.Typer(help="Inventory Management CLI")
BASE_URL = "http://127.0.0.1:5000"


@app.command()
def list():
    """View all inventory items."""
    resp = requests.get(f"{BASE_URL}/inventory")
    if resp.ok:
        for item in resp.json():
            typer.echo(f"[{item['id']}] {item['product_name']} | Stock: {item['stock']} | ${item['price']}")
    else:
        typer.echo("Failed to fetch inventory.", err=True)


@app.command()
def add(name: str, stock: int = 0, price: float = 0.0):
    """Add a new item manually."""
    payload = {"product_name": name, "stock": stock, "price": price}
    resp = requests.post(f"{BASE_URL}/inventory", json=payload)
    typer.echo(resp.json())


@app.command()
def fetch(barcode: str):
    """Fetch product from OpenFoodFacts and add to inventory."""
    resp = requests.post(f"{BASE_URL}/inventory/fetch-external", json={"barcode": barcode})
    if resp.ok:
        typer.echo(f"Added: {resp.json()['product_name']}")
    else:
        typer.echo(resp.json().get("error", "Fetch failed"), err=True)


@app.command()
def update(item_id: int, stock: int = None, price: float = None):
    """Update stock or price of an existing item."""
    payload = {}
    if stock is not None:
        payload["stock"] = stock
    if price is not None:
        payload["price"] = price
    
    if not payload:
        typer.echo("Provide --stock or --price to update.", err=True)
        raise typer.Exit(code=1)
        
    resp = requests.patch(f"{BASE_URL}/inventory/{item_id}", json=payload)
    typer.echo(resp.json())


@app.command()
def delete(item_id: int):
    """Remove an item from inventory."""
    resp = requests.delete(f"{BASE_URL}/inventory/{item_id}")
    typer.echo(resp.json())


if __name__ == "__main__":
    app()