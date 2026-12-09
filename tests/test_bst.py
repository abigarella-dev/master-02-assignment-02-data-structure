# Quick checks for the Binary Search Tree
from data_structures.bst import BinarySearchTree

tree = BinarySearchTree()

# Insert in a non-sorted order
for key in [5, 3, 8, 1, 4, 9]:
    assert tree.insert(key, f"product-{key}") is True
assert len(tree) == 6

# Duplicated keys are rejected
assert tree.insert(5, "duplicated") is False
assert len(tree) == 6

# Search
assert tree.search(4) == "product-4"
assert tree.search(99) is None

# In-order traversal returns the values sorted by key
assert tree.in_order() == ["product-1", "product-3", "product-4", "product-5", "product-8", "product-9"]

# Delete a leaf, a node with one child and a node with two children
assert tree.delete(1) is True
assert tree.delete(8) is True
assert tree.delete(5) is True
assert tree.delete(99) is False
assert tree.in_order() == ["product-3", "product-4", "product-9"]
assert len(tree) == 3

print("All BST tests passed")
