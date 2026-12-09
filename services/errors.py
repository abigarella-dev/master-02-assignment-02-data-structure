# Errors raised by the services

# The requested product or order does not exist
class NotFoundError(Exception):
    """Raised when a product or an order cannot be found."""

# The action conflicts with the current state: not enough stock, invalid status change...
class ConflictError(Exception):
    """Raised when an action is not allowed in the current state."""
