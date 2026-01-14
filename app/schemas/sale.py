from pydantic import BaseModel, Field
from datetime import datetime

# Base schema shared by creation and response models
class SaleBase(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0, description="Quantity must be greater than 0")
    total_amount: float = Field(..., gt=0, description="Total amount must be a positive value")

# Schema for creating a new sale (inherits base)
class SaleCreate(SaleBase):
    pass

# Full sale response model, includes ID and timestamp
class Sale(SaleBase):
    id: int
    sale_date: datetime

    class Config:
        orm_mode = True  # Enables ORM mode for SQLAlchemy models
