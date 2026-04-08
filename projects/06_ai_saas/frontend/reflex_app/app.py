"""
Reflex Frontend for AI SaaS

TODO: Build a complete Reflex app with authentication

Learning objectives:
1. Use Reflex state management
2. Build reactive UI
3. Handle authentication
4. Connect to FastAPI backend

Reference: https://reflex.dev/docs
"""

import reflex as rx
import requests
from typing import Optional

# Configuration
API_URL = "http://localhost:8000"


class State(rx.State):
    """
    TODO: Define application state
    
    State variables:
    - token: JWT token
    - username: Current username
    - email: Current email
    - user_input: AI input text
    - result: AI response
    - error: Error message
    - is_logged_in: Authentication status
    """
    
    token: str = ""
    username: str = ""
    email: str = ""
    password: str = ""
    user_input: str = ""
    result: str = ""
    error: str = ""
    is_logged_in: bool = False
    
    def login(self):
        """
        TODO: Implement login
        
        Steps:
        1. Call /auth/login endpoint
        2. Store token
        3. Set is_logged_in = True
        4. Navigate to dashboard
        """
        raise NotImplementedError("Implement login")
    
    def register(self):
        """TODO: Implement registration"""
        raise NotImplementedError("Implement registration")
    
    def logout(self):
        """TODO: Clear state and logout"""
        raise NotImplementedError("Implement logout")
    
    def predict(self):
        """TODO: Call AI prediction endpoint"""
        raise NotImplementedError("Implement prediction")


def login_page() -> rx.Component:
    """
    TODO: Build login page
    
    Components:
    - Title
    - Username input (bound to State.username)
    - Password input (bound to State.password)
    - Login button (calls State.login)
    - Register link
    """
    return rx.center(
        rx.card(
            rx.vstack(
                rx.heading("AI SaaS", size="lg"),
                rx.heading("Login", size="md"),
                rx.input(
                    placeholder="Username",
                    on_change=State.set_username,
                ),
                rx.input(
                    placeholder="Password",
                    type="password",
                    on_change=State.set_password,
                ),
                rx.button("Login", on_click=State.login, width="100%"),
                rx.link("Create account", href="/register"),
                rx.cond(State.error, rx.text(State.error, color="red")),
            ),
            width="400px",
        ),
    )


def register_page() -> rx.Component:
    """
    TODO: Build registration page
    """
    return rx.center(
        rx.card(
            rx.vstack(
                rx.heading("Create Account", size="lg"),
                rx.input(placeholder="Email", on_change=State.set_email),
                rx.input(placeholder="Username", on_change=State.set_username),
                rx.input(placeholder="Password", type="password", on_change=State.set_password),
                rx.button("Register", on_click=State.register, width="100%"),
                rx.link("Back to login", href="/login"),
            ),
            width="400px",
        ),
    )


def dashboard_page() -> rx.Component:
    """
    TODO: Build dashboard page
    """
    return rx.center(
        rx.vstack(
            rx.hstack(
                rx.heading("AI SaaS", size="lg"),
                rx.button("Logout", on_click=State.logout, variant="outline"),
                width="100%",
                justify="between",
            ),
            rx.card(
                rx.vstack(
                    rx.heading("Ask AI", size="md"),
                    rx.text_area(
                        placeholder="Your question...",
                        on_change=State.set_user_input,
                    ),
                    rx.button("Submit", on_click=State.predict),
                    rx.divider(),
                    rx.text(State.result),
                ),
                width="600px",
            ),
        ),
        width="100%",
    )


def index_page() -> rx.Component:
    """Redirect based on auth status"""
    return rx.cond(
        State.is_logged_in,
        rx.redirect("/dashboard"),
        rx.redirect("/login"),
    )


# Create app
app = rx.App()

# Add pages
app.add_page(index_page, route="/", title="AI SaaS")
app.add_page(login_page, route="/login", title="Login")
app.add_page(register_page, route="/register", title="Register")
app.add_page(dashboard_page, route="/dashboard", title="Dashboard")
