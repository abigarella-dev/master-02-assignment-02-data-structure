# Binary Search Tree (BST) used to store products

# A single node of the tree
class BSTNode:
    def __init__(self, key: int, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None
        self.size = 0

    def __len__(self) -> int:
        return self.size

    # Add a new node and returns False if the key already exists
    def insert(self, key: int, value) -> bool:
        new_node = BSTNode(key, value)

        # If the three is empty, set the new node as the root
        if self.root is None:
            self.root = new_node
            self.size += 1
            return True
        
        # Go down the tree until a free place is found
        current = self.root
        while True:
            if key == current.key:
                return False  # Key already exists

            if key < current.key:
                if current.left is None:
                    current.left = new_node
                    break
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    break
                current = current.right

        self.size += 1
        return True

    # Look for a key and return its value, or None if the key does not exist
    def search(self, key: int):
        current = self.root

        # At each step half of the remaining tree is discarted
        while current is not None:
            if key == current.key:
                return current.value

            current = current.left if key < current.key else current.right

        return None

    # Return all the values sorted by key 
    def in_order(self) -> list:
        result = []
        stack = []
        current = self.root

        while stack or current is not None:
            # Go as far left as possible
            while current is not None:
                stack.append(current)
                current = current.left

            # Visit the node and then move to its right subtree
            current = stack.pop()
            result.append(current.value)
            current = current.right

        return result

    # Remove a node and returns False if the key does not exist
    def delete(self, key: int) -> bool:
        # Find the node to delete and its parent
        parent = None
        current = self.root
        while current is not None and current.key != key:
            parent = current
            current = current.left if key < current.key else current.right

        if current is None:
            return False

        # Case with two children: copy the in-order successor and delete the successor instead
        if current.left is not None and current.right is not None:
            successor_parent = current
            successor = current.right
            
            while successor.left is not None:
                successor_parent = successor
                successor = successor.left

            current.key = successor.key
            current.value = successor.value
            current = successor
            parent = successor_parent

        # Now the node to delete has at most one child
        child = current.left if current.left is not None else current.right
        if parent is None:
            self.root = child
        elif parent.left is current:
            parent.left = child
        else:
            parent.right = child

        self.size -= 1
        return True
    