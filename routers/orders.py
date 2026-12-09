# Manage orders
from fastapi import APIRouter, HTTPException
from models.orders import OrderCreate, OrderResponse, OrderUpdate
from services import order_service
from services.errors import NotFoundError, ConflictError

router = APIRouter(
    prefix = "/orders",
    tags = ["Orders"]   
)

# Create an order
@router.post("", response_model = OrderResponse, status_code = 201)
def create_order(order: OrderCreate):
    items = [item.model_dump() for item in order.items]

    try:
        return order_service.create_order(items)
    except ConflictError as error:
        raise HTTPException(status_code = 409, detail = str(error))
    except NotFoundError as error:
        raise HTTPException(status_code = 404, detail = str(error))

# List all orders
@router.get("", response_model = list[OrderResponse])
def list_orders():
    return order_service.list_orders()

# Get an order by ID
@router.get("/{order_id}", response_model = OrderResponse)
def get_order(order_id: int):
    try:
        return order_service.get_order(order_id)
    except NotFoundError as error:
        raise HTTPException(status_code = 404, detail = str(error))

# Update the items and the status of an order
@router.patch("/{order_id}", response_model = OrderResponse)
def update_order(order_id: int, order: OrderUpdate):
    # Only the changes sent by the client are applied to the order
    changes = order.model_dump(exclude_unset = True, exclude_none = True)

    # If the client does not send anything to update
    if not changes:
        raise HTTPException(status_code = 400, detail = "No changes sent to update the order")
    
    try:
        return order_service.update_order(order_id, changes)
    except NotFoundError as error:
        raise HTTPException(status_code = 404, detail = str(error))
    except ConflictError as error:
        raise HTTPException(status_code = 409, detail = str(error))

# Delete an order by ID
@router.delete("/{order_id}", status_code = 204)
def delete_order(order_id: int):
    try:
        order_service.delete_order(order_id)
    except NotFoundError as error:
        raise HTTPException(status_code = 404, detail = str(error))
