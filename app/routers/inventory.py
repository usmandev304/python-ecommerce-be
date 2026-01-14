from datetime import datetime
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import models, schemas
from app.db import get_db

router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"]
)

# Create new inventory entry
@router.post("/", response_model=schemas.Inventory)
def add_inventory(
    inventory: schemas.InventoryCreate,
    db: Session = Depends(get_db)
):
    db_inventory = models.Inventory(**inventory.dict())
    db.add(db_inventory)
    db.commit()
    db.refresh(db_inventory)
    return db_inventory

# Retrieve all inventory or low stock items
@router.get("/", response_model=List[schemas.Inventory])
def fetch_inventory(
    low_stock: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(models.Inventory)
    if low_stock is not None:
        query = query.filter(models.Inventory.stock_level <= low_stock)
    return query.all()

# Update existing inventory
@router.put("/{inventory_id}", response_model=schemas.Inventory)
def modify_inventory(
    inventory_id: int,
    inventory: schemas.InventoryUpdate,
    db: Session = Depends(get_db)
):
    db_inventory = db.query(models.Inventory).filter(models.Inventory.id == inventory_id).first()
    if not db_inventory:
        raise HTTPException(status_code=404, detail="Inventory not found")

    db_inventory.stock_level = inventory.stock_level
    db_inventory.last_updated = datetime.utcnow()

    db.commit()
    db.refresh(db_inventory)
    return db_inventory
