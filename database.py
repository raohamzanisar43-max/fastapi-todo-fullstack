"""
Database configuration and connection setup for PostgreSQL
"""
import os
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

from config import settings

# Load environment variables
load_dotenv()


def _safe_db_url(url: str) -> str:
    """
    Return a safe, masked version of the database URL for logging.
    Keeps only host and database name visible.
    """
    try:
        # Example: postgresql://user:pass@localhost:5432/list
        without_scheme = url.split("://", 1)[1]
        user_and_rest = without_scheme.split("@", 1)
        rest = user_and_rest[-1]
        host_and_db = rest.split("/", 1)
        host_part = host_and_db[0]
        db_name = host_and_db[1] if len(host_and_db) > 1 else ""
        return f"{host_part}/{db_name}"
    except Exception:
        return "unknown"


# Database configuration (single source of truth from settings)
DATABASE_URL = settings.DATABASE_URL
print(f"Using database: {_safe_db_url(DATABASE_URL)}")

# Create SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=300,
    echo=os.getenv("DEBUG", "False").lower() == "true"
)

# Create SessionLocal class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class for models
Base = declarative_base()

# Dependency to get database session
def get_db():
    """
    Dependency to get database session
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Test database connection
def test_connection():
    """
    Test database connection
    """
    try:
        with engine.connect() as connection:
            print("Database connection successful!")
            return True
    except Exception as e:
        print(f"Database connection failed: {e}")
        return False

# Create all tables
def create_tables():
    """
    Create all database tables
    """
    try:
        Base.metadata.create_all(bind=engine)
        print("Database tables created successfully!")
    except Exception as e:
        print(f"Failed to create database tables: {e}")
        raise
