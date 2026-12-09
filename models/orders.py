# Order data validation
from typing import Literal
from pydantic import BaseModel, Field, field_validator

# Only these values are allowed for the status of an order
OrderStatus = Literal["pending", "shipped", "delivered", "cancelled"]

# One line of an order: which product and how many units
class OrderLine(BaseModel):
    product_id: int = Field(gt = 0)
    quantity: int = Field(gt = 0)

# A product cannot appear twice in the same order
def ensure_unique_products(items):
    if items is None:
        return items

    product_ids = [item.product_id for item in items]
    if len(product_ids) != len(set(product_ids)):
        raise ValueError("A product cannot appear twice in the same order")
    return items

# Infromation required to create an order
class OrderCreate(BaseModel):
    items: list[OrderLine] = Field(min_length = 1)

    @field_validator("items")
    @classmethod

    def check_items(cls, value):
        return ensure_unique_products(value)    

# Data that can edited
class OrderUpdate(BaseModel):
    items: list[OrderLine] | None = Field(default = None, min_length = 1)
    status : OrderStatus | None = None

    @field_validator("items")
    @classmethod

    def check_items(cls, value):
        return ensure_unique_products(value)

# One line of an order with the detailed information of the product
class OrderLineResponse(BaseModel):
    product_id: int
    name: str
    unit_price: float
    quantity: int
    subtotal: float

# Data returned by the API
class OrderResponse(BaseModel):
    id: int
    status: OrderStatus
    items: list[OrderLineResponse]
    total: float
