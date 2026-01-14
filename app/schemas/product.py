from pydantic import BaseModel, Field
from datetime import datetime

# Base schema for category-related data
class CategoryBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=100, description="Category name must be between 3 and 100 characters")

# Schema for creating a category
class CategoryCreate(CategoryBase):
    pass

# Full category schema with ID for API responses
class Category(CategoryBase):
    id: int

    class Config:
        orm_mode = True  # Ensures ORM integration for automatic conversion from SQLAlchemy models

# Base schema for product-related data
class ProductBase(BaseModel):
    name: str = Field(..., min_length=3, max_length=200, description="Product name must be between 3 and 200 characters")
    category_id: int
    price: float = Field(..., gt=0, description="Price must be a positive value")

# Schema for creating a product
class ProductCreate(ProductBase):
    pass

# Full product schema with ID and creation timestamp
class Product(ProductBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True  # Ensures ORM integration for automatic conversion from SQLAlchemy models
