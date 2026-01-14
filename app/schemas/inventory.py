from pydantic import BaseModel, Field
from datetime import datetime

# Base schema for inventory data
class InventoryBase(BaseModel):
    product_id: int
    stock_level: int = Field(..., gt=0, description="Stock level must be greater than zero")

# Schema used when creating a new inventory record
class InventoryCreate(InventoryBase):
    pass

# Schema used when updating existing inventory stock level
class InventoryUpdate(BaseModel):
    stock_level: int = Field(..., gt=0, description="Stock level must be greater than zero")

# Complete inventory schema for API responses
class Inventory(InventoryBase):
    id: int
    last_updated: datetime

    class Config:
        orm_mode = True  
