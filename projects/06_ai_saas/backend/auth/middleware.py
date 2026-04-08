"""
Authentication Middleware

TODO: Implement authentication middleware for FastAPI

Learning objectives:
1. Protect routes with authentication
2. Handle authentication errors
3. Extract user info from requests
4. Implement role-based access (optional)

Reference: FastAPI Security
           https://fastapi.tiangolo.com/tutorial/security/
"""

from fastapi import Request, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Optional

from auth.jwt_handler import decode_access_token


# Routes that don't require authentication
PUBLIC_ROUTES = [
    "/",
    "/health",
    "/auth/login",
    "/auth/register",
    "/docs",
    "/openapi.json",
]


class AuthMiddleware(BaseHTTPMiddleware):
    """
    TODO: Implement authentication middleware
    
    This middleware:
    1. Checks if route is public
    2. If not, validates JWT token
    3. Adds user info to request state
    4. Returns 401 if unauthorized
    """
    
    async def dispatch(self, request: Request, call_next):
        """
        TODO: Process each request
        
        Steps:
        1. Check if route is in PUBLIC_ROUTES
        2. If not, extract Authorization header
        3. Validate JWT token
        4. Add user to request.state.user
        5. Call next middleware/handler
        6. Handle errors appropriately
        
        Args:
            request: The incoming request
            call_next: Next middleware/handler
            
        Returns:
            Response from handler or error
        """
        raise NotImplementedError("Implement auth middleware")


async def get_current_user_id(request: Request) -> Optional[str]:
    """
    TODO: Extract current user ID from request
    
    Args:
        request: Request with user in state
        
    Returns:
        User ID or None
    """
    raise NotImplementedError("Implement get_current_user_id")


def require_role(role: str):
    """
    TODO (Optional): Decorator for role-based access
    
    Usage:
        @app.get("/admin")
        @require_role("admin")
        async def admin_only():
            return {"message": "Admin access"}
    
    Args:
        role: Required role name
        
    Returns:
        Dependency function
    """
    raise NotImplementedError("Implement role requirement")


if __name__ == "__main__":
    print("Auth middleware ready to implement")
