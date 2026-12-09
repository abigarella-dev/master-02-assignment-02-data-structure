# Quick checks for the Pydantic models
from pydantic import ValidationError

from models.products import ProductCreate
from models.orders import OrderCreate, OrderUpdate

def is_rejected(model, data) -> bool:
    try:
        model(**data)
        return False
    except ValidationError:
        return True

# Valid product, with spaces removed from the name
product = ProductCreate(name = "  Teclado  ", price = 25.5, stock = 0)
assert product.name == "Teclado"

# Invalid products
assert is_rejected(ProductCreate, {"name": "", "price": 10, "stock": 1})
assert is_rejected(ProductCreate, {"name": "   ", "price": 10, "stock": 1})
assert is_rejected(ProductCreate, {"name": "Ratón", "price": 0, "stock": 1})
assert is_rejected(ProductCreate, {"name": "Ratón", "price": 10, "stock": -1})

# Valid order
order = OrderCreate(items = [{"product_id": 1, "quantity": 2}, {"product_id": 2, "quantity": 1}])
assert len(order.items) == 2

# Invalid orders
assert is_rejected(OrderCreate, {"items": []})
assert is_rejected(OrderCreate, {"items": [{"product_id": 1, "quantity": 0}]})
assert is_rejected(OrderCreate, {"items": [{"product_id": 1, "quantity": 1}, {"product_id": 1, "quantity": 3}]})

# Partial update: only the status is sent
update = OrderUpdate(status = "shipped")
assert update.model_dump(exclude_unset = True) == {"status": "shipped"}
assert is_rejected(OrderUpdate, {"status": "volando"})

print("All model tests passed")
