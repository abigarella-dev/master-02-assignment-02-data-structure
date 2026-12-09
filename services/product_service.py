# Business logic for products, stored in a Binary Search Tree
from services.errors import ConflictError, NotFoundError
from services.storage import load_products, save_products

# The tree is loaded from the JSON file once when this module is first imported
_products = load_products()

# Next ID to assign, one more than the biggest existing ID
_next_id = max((product["id"] for product in _products.in_order()), default = 0) + 1

# Add a new product and save it
def create_product(data: dict) -> dict:
    global _next_id

    product = {"id": _next_id, **data}
    _products.insert(product["id"], product)
    _next_id += 1

    save_products(_products)
    return product

# Get a product by ID
def get_product(product_id: int) -> dict:
    product = _products.search(product_id)

    if product is None:
        raise NotFoundError(f"Product {product_id} not found")

    return product

# Apply stock changes to several products at once. Everything is checked first, so if one product fails no stock is modified
def change_stock(changes: dict) -> None:
    for product_id, delta in changes.items():
        product = get_product(product_id)

        if product["stock"] + delta < 0:
            raise ConflictError(
                f"Not enough stock for product {product_id}"
                f"(available: {product['stock']}, requested: {-delta})"
            )

    for product_id, delta in changes.items():
        get_product(product_id)["stock"] += delta

    save_products(_products)
