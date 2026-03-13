"""
Configuration settings for the Todo List application
"""
import os
from typing import List
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Settings:
    """Application settings"""
    
    # Database
    # Default points to local PostgreSQL database named "list" with postgres user.
    # Uses psycopg v3 driver. Override via DATABASE_URL in your .env file for production.
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:your_password@localhost:5432/list",
    )
    
    # FastAPI
    DEBUG: bool = os.getenv("DEBUG", "False").lower() == "true"
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-here-change-in-production")
    
    # CORS
    ALLOWED_ORIGINS: List[str] = os.getenv("ALLOWED_ORIGINS", "[*]").strip("[]").replace('"', '').replace(' ', '').split(',')
    if ALLOWED_ORIGINS == ['*']:
        ALLOWED_ORIGINS = ["*"]
    
    # Server
    HOST: str = os.getenv("HOST", "0.0.0.0")
    PORT: int = int(os.getenv("PORT", "8000"))
    
    # Application
    APP_NAME: str = "Todo List API"
    APP_VERSION: str = "2.0.0"
    APP_DESCRIPTION: str = "A professional Todo List API with PostgreSQL backend"
    
    # Database settings
    DB_POOL_SIZE: int = int(os.getenv("DB_POOL_SIZE", "5"))
    DB_MAX_OVERFLOW: int = int(os.getenv("DB_MAX_OVERFLOW", "10"))
    DB_POOL_TIMEOUT: int = int(os.getenv("DB_POOL_TIMEOUT", "30"))
    DB_POOL_RECYCLE: int = int(os.getenv("DB_POOL_RECYCLE", "3600"))

# Create settings instance
settings = Settings()
