# Business logic for orders, stored in a linked list
from data_structures.linked_list import LinkedList
from services import product_service
from services.errors import ConflictError, NotFoundError
from services.storage import load_orders, save_orders

_orders = load_orders()
_next_id = max((order["id"] for order in _orders.traverse()), default = 0) + 1

# Status changes that are allowed from each status
ALLOWED_TRANSITIONS = {
    # From pending you can only move to shipped or cancelled
    "pending": {"shipped", "cancelled"},
    # From shipped you can only move to delivered or cancelled
    "shipped": {"delivered", "cancelled"},
    "delivered": set(),
    "cancelled": set(),
}

# Convert a list of items into a dictionary of quantities
def _quantities(items: list) -> dict:
    return {item["product_id"]: item["quantity"] for item in items}

# Build the detailed response, looking up each product in the BST
def _build_response(order: dict) -> dict:
    lines = []
    for item in order["items"]:
        product = product_service.get_product(item["product_id"])
        lines.append({
            "product_id": product["id"],
            "name": product["name"],
            "unit_price": product["price"],
            "quantity": item["quantity"],
            "subtotal": round(product["price"] * item["quantity"], 2),
        })

    return {
        "id": order["id"],
        "status": order["status"],
        "items": lines,
        "total": round(sum(line["subtotal"] for line in lines), 2),
    }

# Find the stored order or fail
def _get_stored_order(order_id: int) -> dict:
    order = _orders.find(order_id)

    if order is None:
        raise NotFoundError(f"Order {order_id} not found")

    return order

# Create an order. The stock is taken first: if it fails, the order is not created
def create_order(items: list) -> dict:
    global _next_id

    product_service.change_stock(
        {item["product_id"]: -item["quantity"] for item in items}
    )

    order = {"id": _next_id, "status": "pending", "items": items}
    _orders.append(order["id"], order)
    _next_id += 1

    save_orders(_orders)
    return _build_response(order)

def get_order(order_id: int) -> dict:
    return _build_response(_get_stored_order(order_id))

def list_orders() -> list:
    return [_build_response(order) for order in _orders.traverse()]

# Update the items and the status of an order
def update_order(order_id: int, changes: dict) -> dict:
    order = _get_stored_order(order_id)
    current_status = order["status"]
    new_status = changes.get("status", current_status)
    new_items = changes.get("items")

    # The status must follow the allowed flow 
    if new_status != current_status and new_status not in ALLOWED_TRANSITIONS[current_status]:
        raise ConflictError(f"An order cannot go from '{current_status}' to '{new_status}'")

    if new_items is not None:
        if current_status != "pending":
            raise ConflictError("Items can only be edited while the order is pending")
        if new_status == "cancelled":
            raise ConflictError("Items cannot be edited and the order cancelled at the same time")

        # Only the difference is applied: positive = units returned, negative = units taken
        old = _quantities(order["items"])
        new = _quantities(new_items)
        product_service.change_stock(
            {product_id: old.get(product_id, 0) - new.get(product_id, 0)
            for product_id in old.keys() | new.keys()}
        )

    elif new_status == "cancelled" and current_status != "cancelled":
        # Cancelling gives all the units back
        product_service.change_stock(
            {product_id: quantity for product_id, quantity in _quantities(order["items"]).items()}
        )

    updated = {
        **order,
        "status": new_status,
        "items": new_items if new_items is not None else order["items"],
    }
    _orders.update(order_id, updated)

    save_orders(_orders)
    return _build_response(updated)

# Delete an order. The stock is returned unless it was already returned by cancelling
def delete_order(order_id: int) -> None:
    order = _get_stored_order(order_id)

    if order["status"] != "cancelled":
        product_service.change_stock(_quantities(order["items"]))

    _orders.remove(order_id)
    save_orders(_orders)
