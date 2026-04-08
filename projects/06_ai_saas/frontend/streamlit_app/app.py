"""
Streamlit Frontend for AI SaaS

TODO: Build a complete Streamlit app with authentication

Learning objectives:
1. Use Streamlit session state for auth
2. Connect to FastAPI backend
3. Handle user sessions
4. Build multi-page app

Reference: https://docs.streamlit.io
"""

import streamlit as st
import requests
from typing import Optional

# Configuration
API_URL = "http://localhost:8000"


def init_session_state():
    """
    TODO: Initialize session state variables
    
    Variables needed:
    - token: JWT token
    - username: Current username
    - page: Current page
    """
    raise NotImplementedError("Initialize session state")


def login_page():
    """
    TODO: Build login page
    
    Components:
    - Username input
    - Password input
    - Login button
    - Error message display
    - Link to register
    """
    raise NotImplementedError("Build login page")


def register_page():
    """
    TODO: Build registration page
    
    Components:
    - Email input
    - Username input
    - Password input
    - Confirm password input
    - Register button
    - Link to login
    """
    raise NotImplementedError("Build register page")


def dashboard_page():
    """
    TODO: Build main dashboard
    
    Components:
    - User greeting
    - AI input textarea
    - Submit button
    - Response display
    - History sidebar
    - Logout button
    """
    raise NotImplementedError("Build dashboard page")


def call_api(endpoint: str, method: str = "GET", data: dict = None) -> Optional[dict]:
    """
    TODO: Make authenticated API call
    
    Steps:
    1. Get token from session state
    2. Add Authorization header
    3. Make request to backend
    4. Handle errors
    5. Return response
    
    Args:
        endpoint: API endpoint (e.g., "/predict")
        method: HTTP method
        data: Request body
        
    Returns:
        Response dict or None
    """
    raise NotImplementedError("Implement API call")


def main():
    """
    TODO: Main app with page routing
    
    Routing logic:
    - If no token -> show login/register
    - If token -> show dashboard
    """
    st.set_page_config(
        page_title="AI SaaS",
        page_icon="🤖",
        layout="wide"
    )
    
    init_session_state()
    
    # TODO: Add page routing
    st.title("🤖 AI SaaS")
    st.write("TODO: Implement authentication flow")


if __name__ == "__main__":
    main()
