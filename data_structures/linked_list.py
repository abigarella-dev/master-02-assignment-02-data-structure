# Singly linked list used to store orders

# A single node of the list
class ListNode:
    def __init__(self, key: int, value):
        self.key = key
        self.value = value

        # Link to the next node in the list
        self.next = None

class LinkedList:
    def __init__(self):
        # First and last nodes of the list
        self.head = None
        self.tail = None
        self.size = 0

    def __len__(self) -> int:
        return self.size

    # Add a node to the end of the list and returns False if the key already exists
    def append(self, key: int, value) -> bool:
        if self.find(key) is not None:
            return False

        new_node = ListNode(key, value)

        # If the list is empty, the new node is both the first and last
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            # The current last node points to the new one
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return True

    # Look for a key and returns the stored value, or None if it does not exist
    def find(self, key: int):
        current = self.head

        while current is not None:
            if current.key == key:
                return current.value
            current = current.next

        return None

    # Replace the value of and existing node and returns False if the key does not exist
    def update(self, key: int, value) -> bool:
        current = self.head

        while current is not None:
            if current.key == key:
                current.value = value
                return True
            
            current = current.next

        return False

    # Remove a node and returns False if the key does not exist
    def remove(self, key: int) -> bool:
        # Find the node to remove and keep track of the previous one
        previous = None
        current = self.head

        while current is not None and current.key != key:
            previous = current
            current = current.next

        if current is None:
            return False

        # The previous node skips the removed one
        if previous is None:
            self.head = current.next
        else:
            previous.next = current.next

        # If the last node ws¡as removed, the previous one becomes the last
        if current is self.tail:
            self.tail = previous

        self.size -= 1
        return True

    # Return all the values from the first node to the last one
    def traverse(self) -> list:
        values = []
        current = self.head

        while current is not None:
            values.append(current.value)
            current = current.next

        return values
