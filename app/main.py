from fastapi import FastAPI
from app.routers import products, sales, inventory

# Initialize FastAPI application with title and version
app = FastAPI(
    title="E-commerce Admin Dashboard API",
    version="1.0.0",  
    description="API for managing products, sales, and inventory in the E-commerce Admin Dashboard"
)

# Register routers for modular endpoints
app.include_router(products.router)
app.include_router(sales.router)
app.include_router(inventory.router)

# Root endpoint
@app.get("/", tags=["Root"])
def read_root():
    """
    This provides welcome message for our app 
    """
    return {"message": "Welcome to the E-commerce Admin Dashboard API"}
