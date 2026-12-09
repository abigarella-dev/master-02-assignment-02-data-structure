# Product data validation
from pydantic import BaseModel, ConfigDict, Field

# Information required to create a product
class ProductCreate(BaseModel):
    # Spaces at the beginning and at the end of the text are removed
    model_config = ConfigDict(str_strip_whitespace = True)

    name: str = Field(min_length = 1, max_length = 100)
    price: float = Field(gt = 0)
    stock: int = Field(ge = 0)

# Data returned by the API when a product is created
class ProductResponse(BaseModel):
    id: int
    name: str
    price: float
    stock: int
