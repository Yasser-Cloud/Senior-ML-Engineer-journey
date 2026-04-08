"""
NiceGUI Frontend for AI SaaS

TODO: Build a complete NiceGUI app with authentication

Learning objectives:
1. Use NiceGUI for web UI
2. Implement page routing
3. Handle user state
4. Connect to FastAPI backend

Reference: https://nicegui.io
"""

from nicegui import ui
import requests
from typing import Optional

# Configuration
API_URL = "http://localhost:8000"


class AppState:
    """
    TODO: Manage application state
    
    Store:
    - token: JWT token
    - user: User info
    - error: Error messages
    """
    
    def __init__(self):
        self.token: Optional[str] = None
        self.user: Optional[dict] = None
        self.error: str = ""


state = AppState()


@ui.page('/')
def main_page():
    """
    TODO: Main entry point
    
    Redirect to:
    - /login if not authenticated
    - /dashboard if authenticated
    """
    if state.token:
        ui.navigate.to('/dashboard')
    else:
        ui.navigate.to('/login')


@ui.page('/login')
def login_page():
    """
    TODO: Build login page
    
    Components:
    - Title
    - Username input
    - Password input
    - Login button
    - Register link
    - Error notification
    """
    ui.label('AI SaaS').classes('text-h4')
    
    with ui.card().classes('w-96 mx-auto mt-20'):
        ui.label('Login').classes('text-h5 mb-4')
        
        username = ui.input('Username').classes('w-full')
        password = ui.input('Password', password=True).classes('w-full')
        
        # TODO: Implement login logic
        def do_login():
            raise NotImplementedError("Implement login")
        
        ui.button('Login', on_click=do_login).classes('w-full mt-4')
        ui.link('Create account', '/register')


@ui.page('/register')
def register_page():
    """
    TODO: Build registration page
    
    Components:
    - Title
    - Email input
    - Username input
    - Password input
    - Confirm password
    - Register button
    - Login link
    """
    ui.label('AI SaaS').classes('text-h4')
    
    with ui.card().classes('w-96 mx-auto mt-20'):
        ui.label('Create Account').classes('text-h5 mb-4')
        
        email = ui.input('Email').classes('w-full')
        username = ui.input('Username').classes('w-full')
        password = ui.input('Password', password=True).classes('w-full')
        confirm = ui.input('Confirm Password', password=True).classes('w-full')
        
        # TODO: Implement registration
        def do_register():
            raise NotImplementedError("Implement registration")
        
        ui.button('Register', on_click=do_register).classes('w-full mt-4')
        ui.link('Back to login', '/login')


@ui.page('/dashboard')
def dashboard():
    """
    TODO: Build main dashboard
    
    Components:
    - Navigation bar
    - User greeting
    - AI input
    - Response display
    - History sidebar
    - Logout button
    """
    if not state.token:
        ui.navigate.to('/login')
        return
    
    # Header
    with ui.row().classes('w-full justify-between items-center mb-8'):
        ui.label('AI SaaS').classes('text-h4')
        ui.button('Logout', on_click=do_logout)
    
    # Main content
    with ui.card().classes('w-full max-w-4xl mx-auto'):
        ui.label('Ask AI').classes('text-h5 mb-4')
        
        user_input = ui.textarea('Your question:').classes('w-full')
        result = ui.label().classes('mt-4')
        
        # TODO: Implement prediction
        def predict():
            raise NotImplementedError("Implement prediction")
        
        ui.button('Submit', on_click=predict)


def do_logout():
    """TODO: Clear state and redirect to login"""
    raise NotImplementedError("Implement logout")


def call_api(endpoint: str, method: str = "GET", data: dict = None) -> Optional[dict]:
    """TODO: Make authenticated API call"""
    raise NotImplementedError("Implement API call")


# Run app
if __name__ == '__main__':
    ui.run(title='AI SaaS', port=3000)
