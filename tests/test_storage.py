# Quick checks for the JSON serialization
import tempfile
from pathlib import Path

from data_structures.bst import BinarySearchTree
from data_structures.linked_list import LinkedList
from services.storage import save_products, load_products, save_orders, load_orders

# A temporary folder is used so the real data files are never touched
with tempfile.TemporaryDirectory() as folder:
    products_path = Path(folder) / "products.json"
    orders_path = Path(folder) / "orders.json"

    # A missing file gives an empty structure
    assert len(load_products(products_path)) == 0
    assert len(load_orders(orders_path)) == 0

    # Products: save and load back
    tree = BinarySearchTree()
    for product_id in [3, 1, 2]:
        tree.insert(product_id, {"id": product_id, "name": f"Producto {product_id} ñ", "price": 9.99})
    save_products(tree, products_path)

    loaded_tree = load_products(products_path)
    assert len(loaded_tree) == 3
    assert loaded_tree.in_order() == tree.in_order()
    assert loaded_tree.search(2)["name"] == "Producto 2 ñ"

    # Orders: save and load back
    orders = LinkedList()
    orders.append(1, {"id": 1, "items": [{"product_id": 1, "quantity": 2}]})
    orders.append(2, {"id": 2, "items": [{"product_id": 3, "quantity": 1}]})
    save_orders(orders, orders_path)

    loaded_orders = load_orders(orders_path)
    assert len(loaded_orders) == 2
    assert loaded_orders.traverse() == orders.traverse()

    # An empty file is also accepted
    orders_path.write_text("", encoding="utf-8")
    assert len(load_orders(orders_path)) == 0

print("All storage tests passed")
