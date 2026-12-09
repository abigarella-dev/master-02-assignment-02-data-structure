# Serialization and deserialization of products and orders to JSON files
import json
from pathlib import Path
from configuration.config import PRODUCTS_FILE, ORDERS_FILE
from data_structures.bst import BinarySearchTree
from data_structures.linked_list import LinkedList

# Read a JSON file that contains a list
def _read_json(path: Path) -> list:
    if not path.exists():
        return []

    content = path.read_text(encoding = "utf-8")

    if not content.strip():
        return []   

    return json.loads(content)

# Write a list to a JSON file
def _write_json(path: Path, data: list) -> None:
    path.parent.mkdir(parents = True, exist_ok = True)

    # It is written to a temporary file first, and then renamed to avoid data loss in case of an error during writing
    temporary = path.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(data, indent = 2, ensure_ascii = False),
        encoding = "utf-8",
    )

    temporary.replace(path)

# Products: Binary Search Tree (BST) -> JSON
def save_products(tree: BinarySearchTree, path: Path = PRODUCTS_FILE) -> None:
    _write_json(path, tree.in_order())

# Products: JSON -> Binary Search Tree (BST)
def load_products(path: Path = PRODUCTS_FILE) -> BinarySearchTree:
    tree = BinarySearchTree()

    for product in _read_json(path):
        tree.insert(product["id"], product)

    return tree

# Orders: Linked List -> JSON
def save_orders(orders: LinkedList, path: Path = ORDERS_FILE) -> None:
    _write_json(path, orders.traverse())

# Orders: JSON -> Linked List
def load_orders(path: Path = ORDERS_FILE) -> LinkedList:
    orders = LinkedList()

    for order in _read_json(path):
        orders.append(order["id"], order)

    return orders
