# Manage products
from fastapi import APIRouter, HTTPException
from models.products import ProductCreate, ProductResponse
from services import product_service
from services.errors import NotFoundError

router = APIRouter(
    prefix = "/products",
    tags = ["Products"]
)

# Create a product
@router.post("", response_model = ProductResponse, status_code = 201)
def create_product(product: ProductCreate):
    return product_service.create_product(product.model_dump())

# Get a product by ID
@router.get("/{product_id}", response_model = ProductResponse)
def get_product(product_id: int):
    try:
        return product_service.get_product(product_id)
    except NotFoundError as error:
        raise HTTPException(status_code = 404, detail = str(error))
