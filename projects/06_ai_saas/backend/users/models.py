"""
User SQLAlchemy Model

TODO: Define user database model

Learning objectives:
1. Design user schema
2. Use SQLAlchemy ORM
3. Handle relationships
4. Implement soft delete

Reference: SQLAlchemy Documentation
           https://docs.sqlalchemy.org/
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class User(Base):
    """
    TODO: Implement User model
    
    Fields to include:
    - id: Primary key
    - email: Unique email
    - username: Unique username
    - hashed_password: Bcrypt hash
    - is_active: Account status
    - is_superuser: Admin flag
    - created_at: Timestamp
    - updated_at: Last update
    """
    
    __tablename__ = "users"
    
    # TODO: Define columns
    # id = Column(Integer, primary_key=True, index=True)
    # email = Column(String, unique=True, index=True)
    # ...
    
    def __repr__(self):
        """
        TODO: Implement string representation
        """
        raise NotImplementedError("Implement __repr__")
    
    def to_dict(self):
        """
        TODO: Convert to dictionary (exclude password!)
        
        Returns:
            dict: User data without sensitive fields
        """
        raise NotImplementedError("Implement to_dict")


class UserSession(Base):
    """
    TODO (Optional): Track user sessions
    
    Useful for:
    - Revoking sessions
    - Tracking login history
    - Security audits
    """
    
    __tablename__ = "user_sessions"
    
    # TODO: Define columns
    # id, user_id, token, expires_at, created_at


class UserFile(Base):
    """
    TODO (Optional): Store user file uploads
    
    For applications that handle file uploads
    """
    
    __tablename__ = "user_files"
    
    # TODO: Define columns
    # id, user_id, filename, file_path, file_size, created_at


class ChatHistory(Base):
    """
    TODO (Optional): Store chat history
    
    For AI assistant applications
    """
    
    __tablename__ = "chat_history"
    
    # TODO: Define columns
    # id, user_id, role, content, created_at


if __name__ == "__main__":
    print("User models defined")
    # TODO: Test model creation
    # user = User(email="test@example.com", username="testuser", ...)
