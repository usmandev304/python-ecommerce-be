from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas
from app.db import get_db

router = APIRouter(
    prefix="/products",
    tags=["Products"]
)

# Create a new product
@router.post("/", response_model=schemas.Product)
def add_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db)
):
    db_product = models.Product(**product.dict())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product

# Retrieve all products
@router.get("/", response_model=List[schemas.Product])
def fetch_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

# Create a new category
@router.post("/categories/", response_model=schemas.Category)
def add_category(
    category: schemas.CategoryCreate,
    db: Session = Depends(get_db)
):
    db_category = models.Category(**category.dict())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category
