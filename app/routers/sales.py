from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from typing import List, Optional
from datetime import datetime

from app import models, schemas
from app.db import get_db

router = APIRouter(
    prefix="/sales",
    tags=["Sales"]
)

# Helper function to validate date format (ISO 8601)
def validate_date(date_str: Optional[str]) -> Optional[datetime]:
    if not date_str:
        return None
    try:
        return datetime.fromisoformat(date_str.replace("Z", "+00:00"))
    except ValueError:
        raise HTTPException(status_code=422, detail=f"Invalid date format: {date_str}. Use ISO 8601 format (e.g., YYYY-MM-DD)")

# Helper function to validate period (daily, weekly, monthly, yearly)
def validate_period(period: str):
    valid_periods = ["daily", "weekly", "monthly", "yearly"]
    if period not in valid_periods:
        raise HTTPException(status_code=400, detail="Invalid period. Choose from 'daily', 'weekly', 'monthly', 'yearly'.")

# Endpoint to create a sale
@router.post("/", response_model=schemas.Sale)
def create_sale(sale: schemas.SaleCreate, db: Session = Depends(get_db)):
    try:
        db_sale = models.Sale(**sale.dict())
        db.add(db_sale)
        db.commit()
        db.refresh(db_sale)
        return db_sale
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to create sale")

# Endpoint to retrieve sales based on filters
@router.get("/", response_model=List[schemas.Sale])
def get_sales(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    product_id: Optional[int] = None,
    category_id: Optional[int] = None,
    limit: int = 100,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    start_date_dt = validate_date(start_date)
    end_date_dt = validate_date(end_date)

    query = db.query(models.Sale).join(models.Product)
    
    if start_date_dt:
        query = query.filter(models.Sale.sale_date >= start_date_dt)
    if end_date_dt:
        query = query.filter(models.Sale.sale_date <= end_date_dt)
    if product_id:
        query = query.filter(models.Sale.product_id == product_id)
    if category_id:
        query = query.filter(models.Product.category_id == category_id)

    return query.offset(offset).limit(limit).all()

# Endpoint to get revenue by period (daily, weekly, monthly, yearly)
@router.get("/revenue/")
def get_revenue(
    period: str = "daily",
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    validate_period(period)

    start_date_dt = validate_date(start_date)
    end_date_dt = validate_date(end_date)

    if period == "daily":
        group_by = func.date(models.Sale.sale_date)
    elif period == "weekly":
        group_by = extract('week', models.Sale.sale_date)
    elif period == "monthly":
        group_by = extract('month', models.Sale.sale_date)
    else:
        group_by = extract('year', models.Sale.sale_date)

    query = db.query(
        group_by.label("period"),
        func.sum(models.Sale.total_amount).label("revenue")
    ).group_by(group_by)

    if start_date_dt:
        query = query.filter(models.Sale.sale_date >= start_date_dt)
    if end_date_dt:
        query = query.filter(models.Sale.sale_date <= end_date_dt)

    return [{"period": r.period, "revenue": r.revenue} for r in query.all()]

# Endpoint to get revenue by category
@router.get("/revenue/by-category/")
def get_revenue_by_category(
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    start_date_dt = validate_date(start_date)
    end_date_dt = validate_date(end_date)

    query = db.query(
        models.Category.name.label("category"),
        func.coalesce(func.sum(models.Sale.total_amount), 0).label("revenue")
    ).select_from(models.Category) \
     .join(models.Product, models.Product.category_id == models.Category.id) \
     .outerjoin(models.Sale, models.Sale.product_id == models.Product.id) \
     .group_by(models.Category.name)

    if start_date_dt:
        query = query.filter(models.Sale.sale_date >= start_date_dt)
    if end_date_dt:
        query = query.filter(models.Sale.sale_date <= end_date_dt)

    return [{"category": r.category, "revenue": float(r.revenue)} for r in query.all()]
