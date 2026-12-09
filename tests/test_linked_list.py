# Quick checks for the linked list
from data_structures.linked_list import LinkedList

orders = LinkedList()

# Append keeps the insertion order
for key in [1, 2, 3]:
    assert orders.append(key, f"order-{key}") is True
assert len(orders) == 3
assert orders.traverse() == ["order-1", "order-2", "order-3"]

# Duplicated keys are rejected
assert orders.append(2, "duplicated") is False
assert len(orders) == 3

# Find
assert orders.find(2) == "order-2"
assert orders.find(99) is None

# Update
assert orders.update(2, "order-2-updated") is True
assert orders.update(99, "nothing") is False
assert orders.find(2) == "order-2-updated"

# Remove the middle node, the first node and the last node
assert orders.remove(2) is True
assert orders.traverse() == ["order-1", "order-3"]
assert orders.remove(1) is True
assert orders.traverse() == ["order-3"]
assert orders.remove(3) is True
assert orders.traverse() == []
assert orders.remove(99) is False
assert len(orders) == 0

# The list still works after being emptied (checks that tail was updated)
assert orders.append(10, "order-10") is True
assert orders.append(11, "order-11") is True
assert orders.traverse() == ["order-10", "order-11"]

print("All linked list tests passed")
