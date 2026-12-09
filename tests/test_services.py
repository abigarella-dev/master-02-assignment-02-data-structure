# Quick checks for the services (a temporary folder is used, real data is never touched)
import json
import os
import tempfile
from pathlib import Path

folder = tempfile.TemporaryDirectory()
os.environ["DATA_DIR"] = folder.name

# These imports must come after setting DATA_DIR
from services import product_service, order_service
from services.errors import ConflictError, NotFoundError

def raises(error, function, *args) -> bool:
    try:
        function(*args)
        return False
    except error:
        return True

def stock(product_id: int) -> int:
    return product_service.get_product(product_id)["stock"]

# Products
keyboard = product_service.create_product({"name": "Teclado", "price": 25.0, "stock": 10})
mouse = product_service.create_product({"name": "Ratón", "price": 10.0, "stock": 5})
assert keyboard["id"] == 1 and mouse["id"] == 2
assert raises(NotFoundError, product_service.get_product, 99)

# Create an order: the stock is taken and the response has the product details
order = order_service.create_order([
    {"product_id": 1, "quantity": 2},
    {"product_id": 2, "quantity": 1},
])
assert order["id"] == 1 and order["status"] == "pending"
assert order["items"][0]["name"] == "Teclado"
assert order["total"] == 60.0
assert stock(1) == 8 and stock(2) == 4

# Failed orders do not change anything
assert raises(ConflictError, order_service.create_order, [
    {"product_id": 1, "quantity": 1}, {"product_id": 2, "quantity": 99}])
assert raises(NotFoundError, order_service.create_order, [
    {"product_id": 1, "quantity": 1}, {"product_id": 99, "quantity": 1}])
assert stock(1) == 8 and stock(2) == 4
assert len(order_service.list_orders()) == 1

# Edit the items: only the difference is applied
updated = order_service.update_order(1, {"items": [{"product_id": 1, "quantity": 5}]})
assert updated["total"] == 125.0
assert stock(1) == 5 and stock(2) == 5
assert raises(ConflictError, order_service.update_order, 1,
              {"items": [{"product_id": 1, "quantity": 99}]})
assert raises(ConflictError, order_service.update_order, 1,
              {"items": [{"product_id": 1, "quantity": 1}], "status": "cancelled"})
assert stock(1) == 5

# Status flow
order_service.update_order(1, {"status": "shipped"})
assert raises(ConflictError, order_service.update_order, 1,
              {"items": [{"product_id": 1, "quantity": 1}]})
assert raises(ConflictError, order_service.update_order, 1, {"status": "pending"})

# Cancelling returns the stock, and a cancelled order is final
order_service.update_order(1, {"status": "cancelled"})
assert stock(1) == 10 and stock(2) == 5
assert raises(ConflictError, order_service.update_order, 1, {"status": "pending"})

# Deleting a cancelled order does not return the stock twice
order_service.delete_order(1)
assert stock(1) == 10
assert raises(NotFoundError, order_service.get_order, 1)

# Deleting a pending order returns its stock
second = order_service.create_order([{"product_id": 2, "quantity": 3}])
assert second["id"] == 2 and stock(2) == 2
order_service.delete_order(2)
assert stock(2) == 5
assert raises(NotFoundError, order_service.delete_order, 2)

# Everything was saved in the JSON files
saved_products = json.loads((Path(folder.name) / "products.json").read_text(encoding="utf-8"))
saved_orders = json.loads((Path(folder.name) / "orders.json").read_text(encoding="utf-8"))
assert [product["stock"] for product in saved_products] == [10, 5]
assert saved_orders == []

folder.cleanup()
print("All service tests passed")
