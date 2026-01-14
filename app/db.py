from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Database connection URL from environment
DATABASE_URL = os.getenv("DATABASE_URL")

# Initialize database engine (create_engine handles connection pooling automatically)
engine = create_engine(DATABASE_URL, pool_size=10, max_overflow=20, pool_timeout=30)

# Create a configured session class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for ORM models
Base = declarative_base()

# Dependency to get a DB session in routes
def get_db():
    """
    Dependency that provides a DB session for the route.
    It will yield a session and ensure it is properly closed after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
