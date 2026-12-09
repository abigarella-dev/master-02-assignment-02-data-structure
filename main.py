from fastapi import FastAPI
from routers import orders, products

# Create the FastAPI app
app = FastAPI(
    title = "Orders and Products API",
    description = "REST API for managing orders and products using BST and linked list data structures",
)

# Register the endpoints for each router within thee app
app.include_router(orders.router)
app.include_router(products.router)

# Initial welcome endpoint
@app.get("/")
def root():
    return {"message": "Welcome to the Orders and Products API"
    }
