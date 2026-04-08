"""
Database Connection

TODO: Set up SQLAlchemy database connection

Learning objectives:
1. Configure database connection
2. Handle connection pooling
3. Set up session management
4. Handle migrations

Reference: SQLAlchemy Documentation
"""

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from typing import Generator
import os

# Configuration - use environment variables in production
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://user:password@localhost:5432/ai_saas"
)

# SQLite alternative for development
# DATABASE_URL = "sqlite:///./ai_saas.db"

# TODO: Create engine with appropriate settings
engine = None  # create_engine(DATABASE_URL, ...)

# TODO: Create session factory
SessionLocal = None  # sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    """
    TODO: Dependency to get database session
    
    Usage in FastAPI:
        @app.get("/users")
        def get_users(db: Session = Depends(get_db)):
            return db.query(User).all()
    
    Yields:
        Database session
        
    Note: Session is automatically closed after request
    """
    raise NotImplementedError("Implement database session dependency")


def init_db():
    """
    TODO: Initialize database
    
    Steps:
    1. Create all tables
    2. Create initial data (if needed)
    """
    raise NotImplementedError("Implement database initialization")


def drop_db():
    """TODO: Drop all tables (for testing)"""
    raise NotImplementedError("Implement database drop")


if __name__ == "__main__":
    print("Database connection module")
    # TODO: Test connection
