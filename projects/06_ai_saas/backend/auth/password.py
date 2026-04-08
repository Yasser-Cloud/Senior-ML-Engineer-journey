"""
Password Hashing

TODO: Implement secure password hashing and verification

Learning objectives:
1. Hash passwords securely with bcrypt
2. Verify passwords against hashes
3. Understand why bcrypt is preferred
4. Handle password security best practices

Reference: bcrypt documentation
           https://pypi.org/project/bcrypt/
"""

import bcrypt
from typing import Tuple


def hash_password(password: str) -> str:
    """
    TODO: Hash a password using bcrypt
    
    Steps:
    1. Convert password to bytes
    2. Generate salt
    3. Hash password with salt
    4. Return hashed password as string
    
    Args:
        password: Plain text password
        
    Returns:
        Hashed password string
        
    Example:
        hashed = hash_password("my_password")
        # Store 'hashed' in database
    """
    raise NotImplementedError("Implement password hashing")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    TODO: Verify a password against its hash
    
    Steps:
    1. Convert both to bytes
    2. Use bcrypt.checkpw() to compare
    3. Return True if match, False otherwise
    
    Args:
        plain_password: Password to verify
        hashed_password: Stored hash from database
        
    Returns:
        True if password matches, False otherwise
        
    Example:
        is_valid = verify_password("my_password", stored_hash)
    """
    raise NotImplementedError("Implement password verification")


def validate_password_strength(password: str) -> Tuple[bool, list]:
    """
    TODO (Optional): Validate password strength
    
    Checks:
    - Minimum length (8+ characters)
    - Contains uppercase
    - Contains lowercase
    - Contains number
    - Contains special character
    
    Args:
        password: Password to validate
        
    Returns:
        Tuple of (is_valid, list of issues)
        
    Example:
        valid, issues = validate_password_strength("weak")
        # valid: False, issues: ["Too short", "No uppercase", ...]
    """
    raise NotImplementedError("Implement password validation")


if __name__ == "__main__":
    # TODO: Test your password functions
    print("Testing password hashing...")
    
    # Test hashing
    # hashed = hash_password("test_password")
    # print(f"Hashed: {hashed}")
    
    # Test verification
    # is_valid = verify_password("test_password", hashed)
    # print(f"Valid: {is_valid}")
    
    # Test wrong password
    # is_valid = verify_password("wrong_password", hashed)
    # print(f"Wrong password valid: {is_valid}")
