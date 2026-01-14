import sys
import os
from datetime import datetime, timedelta
import random

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Allow imports from parent directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Import database models
from app.models import Base, Product, Sale, Inventory, Category

# Load environment variables
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")

# Setup database engine and session
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def create_categories(db):
    category_names = ["Electronics", "Clothing", "Books", "Home & Kitchen"]
    categories = [Category(name=name) for name in category_names]
    db.add_all(categories)
    db.commit()

def create_products(db):
    products = [
        {"name": "Laptop", "category_id": 1, "price": 999.99},
        {"name": "T-Shirt", "category_id": 2, "price": 19.99},
        {"name": "Novel", "category_id": 3, "price": 14.99},
        {"name": "Blender", "category_id": 4, "price": 49.99},
    ]
    db.add_all([Product(**product) for product in products])
    db.commit()

def create_sales(db):
    for _ in range(100):
        product_id = random.randint(1, 4)
        quantity = random.randint(1, 10)
        product = db.query(Product).filter(Product.id == product_id).first()
        if not product:
            continue  # Skip if product not found
        total = quantity * product.price
        sale_date = datetime(2025, 1, 1) + timedelta(days=random.randint(0, 130))
        db.add(Sale(
            product_id=product_id,
            quantity=quantity,
            total_amount=total,
            sale_date=sale_date
        ))
    db.commit()

def create_inventory(db):
    inventories = [
        Inventory(product_id=pid, stock_level=random.randint(10, 100))
        for pid in range(1, 5)
    ]
    db.add_all(inventories)
    db.commit()

def populate_demo_data():
    db = SessionLocal()
    try:
        create_categories(db)
        create_products(db)
        create_sales(db)
        create_inventory(db)
        print("✔️ Demo data populated successfully!")
    finally:
        db.close()

if __name__ == "__main__":
    # Create tables and insert demo data
    Base.metadata.create_all(bind=engine)
    populate_demo_data()
