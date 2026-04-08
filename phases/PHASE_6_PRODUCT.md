# Phase 6: AI Product Engineering

> Transform your ML project into a real usable AI product

---

## Overview

| Aspect | Details |
|--------|---------|
| **Duration** | 2 months (8 weeks) |
| **Goal** | Build AI SaaS with authentication, frontend, and deployment |
| **Prerequisites** | Phase 1-5 completed |
| **Frontend Options** | Streamlit / NiceGUI / Reflex |
| **Level** | Senior AI Engineer |

---

## Learning Objectives

By the end of this phase, you will be able to:

- [ ] Implement user authentication (JWT)
- [ ] Design user database schemas
- [ ] Build web frontend with Python (no JavaScript needed)
- [ ] Handle user sessions and state
- [ ] Deploy full-stack AI application
- [ ] Transform ML models into products users can interact with

---

## Phase Structure

```
Week 1-2: Authentication & User Management
Week 3-4: Frontend Development (Streamlit / NiceGUI / Reflex)
Week 5-6: Database & State Management
Week 7-8: Deployment & Production
```

---

## Week 1-2: Authentication & User Management

### Learning Goals
- Understand JWT (JSON Web Tokens)
- Implement secure password hashing
- Build registration and login endpoints
- Create authentication middleware

### Key Concepts

| Concept | Description |
|---------|-------------|
| JWT | Stateless authentication tokens |
| bcrypt | Password hashing algorithm |
| OAuth2 | Industry-standard auth framework |
| Middleware | Request processing layer |

### Tasks

#### Week 1: JWT & Password Basics
- [ ] Day 1-2: Learn JWT structure and usage
- [ ] Day 3-4: Implement password hashing with bcrypt
- [ ] Day 5-6: Create JWT token generation/validation
- [ ] Day 7: Write unit tests for auth functions

#### Week 2: User Endpoints
- [ ] Day 8-9: Design user database schema
- [ ] Day 10-11: Build registration endpoint
- [ ] Day 12-13: Build login endpoint
- [ ] Day 14: Add authentication middleware

### 🏢 Learn from Real Systems

| Company | How They Use This | Key Learning |
|---------|-------------------|--------------|
| Auth0 | Enterprise auth service | JWT best practices |
| Supabase | Open-source Firebase | Auth + database integration |
| Clerk | Modern auth for startups | Session management |

### Files to Implement

```
backend/auth/
├── jwt_handler.py     # TODO: JWT creation/validation
├── password.py        # TODO: Password hashing
└── middleware.py      # TODO: Auth middleware

backend/users/
├── models.py          # TODO: User SQLAlchemy model
├── routes.py          # TODO: Register/login endpoints
└── database.py        # TODO: Database connection
```

### Resources

| Resource | Type | Link |
|----------|------|------|
| FastAPI Security | Docs | [fastapi.tiangolo.com/tutorial/security/](https://fastapi.tiangolo.com/tutorial/security/) |
| JWT.io | Tool | [jwt.io](https://jwt.io) |
| OAuth2 Simplified | Article | Search "OAuth2 simplified" |

---

## Week 3-4: Frontend Development

### Learning Goals
- Build web UI using Python only
- Connect frontend to FastAPI backend
- Handle user sessions in frontend
- Create multi-page applications

### GUI Framework Options

Choose **one** based on your preference:

| Framework | Best For | Difficulty | Time to Build |
|-----------|----------|------------|---------------|
| **Streamlit** | Data apps, quick prototypes | ⭐ Easiest | Hours |
| **NiceGUI** | Full web apps, clean code | ⭐⭐ Easy | Days |
| **Reflex** | Production apps, React-like | ⭐⭐⭐ Medium | Days |
| **Gradio** | ML demos | ⭐ Easiest | Hours |

### Option 1: Streamlit

**When to use:** Quick data apps, ML demos, internal tools

```python
# Example: Streamlit App
import streamlit as st
import requests

st.set_page_config(page_title="AI Assistant", page_icon="🤖")

st.title("🤖 AI Assistant")

# Session state for auth
if "token" not in st.session_state:
    st.session_state.token = None

if not st.session_state.token:
    # Login form
    with st.form("login"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")
        
        if submit:
            # Call FastAPI login
            response = requests.post(
                "http://localhost:8000/auth/login",
                data={"username": username, "password": password}
            )
            if response.ok:
                st.session_state.token = response.json()["access_token"]
                st.rerun()
            else:
                st.error("Invalid credentials")
else:
    # Main app
    user_input = st.text_area("Ask something:")
    if st.button("Submit"):
        headers = {"Authorization": f"Bearer {st.session_state.token}"}
        response = requests.post(
            "http://localhost:8000/predict",
            json={"text": user_input},
            headers=headers
        )
        st.write(response.json()["result"])
    
    if st.button("Logout"):
        st.session_state.token = None
        st.rerun()
```

**Strengths:**
- Fastest to learn and build
- Great for ML/data visualization
- Large community, many examples
- Built-in caching

**Limitations:**
- Less customization
- Session state can be tricky
- Not ideal for complex apps

---

### Option 2: NiceGUI (Recommended for SaaS)

**When to use:** Full web applications, production apps, clean code

```python
# Example: NiceGUI App
from nicegui import ui
import requests

# State management
class AppState:
    def __init__(self):
        self.token = None
        self.user = None

state = AppState()

# Login page
@ui.page('/login')
def login_page():
    ui.label('AI Assistant').classes('text-h4 mb-4')
    
    with ui.card().classes('w-96'):
        username = ui.input('Username').classes('w-full')
        password = ui.input('Password', password=True).classes('w-full')
        
        def do_login():
            response = requests.post(
                "http://localhost:8000/auth/login",
                data={"username": username.value, "password": password.value}
            )
            if response.ok:
                state.token = response.json()["access_token"]
                ui.navigate.to('/dashboard')
            else:
                ui.notify('Invalid credentials', color='negative')
        
        ui.button('Login', on_click=do_login).classes('w-full mt-4')
        ui.link('Register', '/register')

# Dashboard page
@ui.page('/dashboard')
def dashboard():
    if not state.token:
        ui.navigate.to('/login')
        return
    
    ui.label('AI Assistant').classes('text-h4 mb-4')
    
    with ui.card().classes('w-full max-w-2xl'):
        user_input = ui.textarea('Ask something:').classes('w-full')
        result = ui.label().classes('mt-4')
        
        def predict():
            headers = {"Authorization": f"Bearer {state.token}"}
            response = requests.post(
                "http://localhost:8000/predict",
                json={"text": user_input.value},
                headers=headers
            )
            result.text = response.json()["result"]
        
        ui.button('Submit', on_click=predict)
        ui.button('Logout', on_click=lambda: ui.navigate.to('/login'))

# Run app
ui.run(title='AI Assistant', port=3000)
```

**Strengths:**
- Clean, Pythonic syntax
- Full control over UI
- Better for production apps
- Async support
- Easy authentication integration

**Limitations:**
- Smaller community than Streamlit
- Newer framework

---

### Option 3: Reflex (Modern, React-like)

**When to use:** Production apps, need React-like experience, team collaboration

```python
# Example: Reflex App
import reflex as rx
import requests

class State(rx.State):
    token: str = ""
    username: str = ""
    password: str = ""
    user_input: str = ""
    result: str = ""
    is_logged_in: bool = False
    error: str = ""

    def login(self):
        response = requests.post(
            "http://localhost:8000/auth/login",
            data={"username": self.username, "password": self.password}
        )
        if response.ok:
            self.token = response.json()["access_token"]
            self.is_logged_in = True
            self.error = ""
        else:
            self.error = "Invalid credentials"

    def predict(self):
        headers = {"Authorization": f"Bearer {self.token}"}
        response = requests.post(
            "http://localhost:8000/predict",
            json={"text": self.user_input},
            headers=headers
        )
        self.result = response.json()["result"]

    def logout(self):
        self.token = ""
        self.is_logged_in = False

def login_page():
    return rx.center(
        rx.card(
            rx.vstack(
                rx.heading("AI Assistant", size="lg"),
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
                rx.cond(State.error, rx.text(State.error, color="red")),
            ),
            width="400px",
        ),
    )

def dashboard():
    return rx.center(
        rx.card(
            rx.vstack(
                rx.heading("AI Assistant", size="lg"),
                rx.text_area(
                    placeholder="Ask something...",
                    on_change=State.set_user_input,
                ),
                rx.button("Submit", on_click=State.predict),
                rx.text(State.result),
                rx.button("Logout", on_click=State.logout, variant="outline"),
            ),
            width="600px",
        ),
    )

app = rx.App()
app.add_page(login_page, route="/login", title="Login")
app.add_page(dashboard, route="/", title="Dashboard")
```

**Strengths:**
- State management built-in
- Full-stack Python
- Great for teams (like React)
- Deploy to Reflex cloud easily

**Limitations:**
- Steeper learning curve
- More verbose than Streamlit

---

### Option 4: Gradio (Quick ML Demos)

**When to use:** ML model demos, quick sharing, Hugging Face Spaces

```python
# Example: Gradio App
import gradio as gr
import requests

def predict(text, token):
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.post(
        "http://localhost:8000/predict",
        json={"text": text},
        headers=headers
    )
    return response.json()["result"]

demo = gr.Interface(
    fn=predict,
    inputs=[
        gr.Textbox(label="Ask something:"),
        gr.Textbox(label="API Token", type="password"),
    ],
    outputs=gr.Textbox(label="Response"),
    title="AI Assistant",
    description="Enter your question and API token"
)

demo.launch()
```

**Strengths:**
- Fastest to build ML demos
- Built-in sharing
- Hugging Face Spaces integration
- Great for quick prototypes

**Limitations:**
- Not ideal for full applications
- Limited authentication support

---

### Tasks

#### Week 3: Learn Your Chosen Framework
- [ ] Day 1-2: Follow official tutorial
- [ ] Day 3-4: Build simple example app
- [ ] Day 5-6: Learn session management
- [ ] Day 7: Build login/register pages

#### Week 4: Connect to Backend
- [ ] Day 8-9: Connect frontend to FastAPI
- [ ] Day 10-11: Build main dashboard
- [ ] Day 12-13: Add ML model integration
- [ ] Day 14: Polish UI/UX

### 🏢 Learn from Real Systems

| Company | Frontend | Key Learning |
|---------|----------|--------------|
| Perplexity AI | React | Clean chat interface |
| ChatGPT | React | Simple, intuitive UI |
| Claude | React | Document handling |

### Resources

| Resource | Type | Link |
|----------|------|------|
| Streamlit Docs | Docs | [docs.streamlit.io](https://docs.streamlit.io) |
| NiceGUI Docs | Docs | [nicegui.io](https://nicegui.io) |
| Reflex Docs | Docs | [reflex.dev/docs](https://reflex.dev/docs) |
| Gradio Docs | Docs | [gradio.app/docs](https://gradio.app/docs) |

---

## Week 5-6: Database & State Management

### Learning Goals
- Design production database schema
- Implement SQLAlchemy ORM
- Handle file uploads
- Manage user sessions across requests

### Database Schema

```sql
-- Users table
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    is_superuser BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- User sessions (optional, for tracking)
CREATE TABLE sessions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    token VARCHAR(500) NOT NULL,
    expires_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- User files/uploads (optional)
CREATE TABLE user_files (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    filename VARCHAR(255) NOT NULL,
    file_path VARCHAR(500) NOT NULL,
    file_size INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- User chat history (optional)
CREATE TABLE chat_history (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    role VARCHAR(20) NOT NULL,  -- 'user' or 'assistant'
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Tasks

#### Week 5: Database Setup
- [ ] Day 1-2: Set up PostgreSQL locally
- [ ] Day 3-4: Create SQLAlchemy models
- [ ] Day 5-6: Build CRUD operations
- [ ] Day 7: Write database tests

#### Week 6: Advanced Features
- [ ] Day 8-9: Implement file uploads
- [ ] Day 10-11: Add chat history
- [ ] Day 12-13: Query optimization
- [ ] Day 14: Database migrations with Alembic

### Files to Implement

```
database/
├── schema.sql          # SQL schema
├── connection.py       # TODO: Database connection
└── models.py           # TODO: SQLAlchemy models

backend/
├── files/              # TODO: File upload handling
└── history/            # TODO: Chat history endpoints
```

---

## Week 7-8: Deployment & Production

### Learning Goals
- Deploy full-stack application
- Set up production database
- Configure environment variables
- Implement monitoring

### Architecture

```
┌─────────────────────────────────────────────────────────┐
│                     Docker Compose                       │
│                                                          │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────┐  │
│  │  Frontend   │  │  Backend    │  │   Database      │  │
│  │ (Streamlit/ │  │ (FastAPI)   │  │ (PostgreSQL)    │  │
│  │  NiceGUI/   │  │   :8000     │  │     :5432       │  │
│  │  Reflex)    │  │             │  │                 │  │
│  │   :3000     │  │             │  │                 │  │
│  └─────────────┘  └─────────────┘  └─────────────────┘  │
│         │                │                   │          │
│         └────────────────┴───────────────────┘          │
│                         │                                │
│                  ┌──────▼──────┐                        │
│                  │   Nginx     │                        │
│                  │   :80/443   │                        │
│                  └─────────────┘                        │
└─────────────────────────────────────────────────────────┘
```

### Docker Compose Template

```yaml
version: '3.8'

services:
  db:
    image: postgres:15
    environment:
      POSTGRES_USER: ${DB_USER}
      POSTGRES_PASSWORD: ${DB_PASSWORD}
      POSTGRES_DB: ai_saas
    volumes:
      - postgres_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U ${DB_USER}"]
      interval: 5s
      timeout: 5s
      retries: 5

  backend:
    build: ./backend
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: postgresql://${DB_USER}:${DB_PASSWORD}@db:5432/ai_saas
      SECRET_KEY: ${SECRET_KEY}
      ALGORITHM: HS256
      ACCESS_TOKEN_EXPIRE_MINUTES: 30
    depends_on:
      db:
        condition: service_healthy
    volumes:
      - ./backend:/app

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      API_URL: http://backend:8000
    depends_on:
      - backend

  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf
    depends_on:
      - frontend
      - backend

volumes:
  postgres_data:
```

### Tasks

#### Week 7: Docker Setup
- [ ] Day 1-2: Create Dockerfiles for backend/frontend
- [ ] Day 3-4: Configure docker-compose.yml
- [ ] Day 5-6: Set up Nginx reverse proxy
- [ ] Day 7: Test local deployment

#### Week 8: Production Deployment
- [ ] Day 8-9: Set up environment variables
- [ ] Day 10-11: Deploy to cloud (Render/Railway)
- [ ] Day 12-13: Configure monitoring
- [ ] Day 14: Final documentation

### Files to Implement

```
06_ai_saas/
├── docker-compose.yml      # TODO: Full stack deployment
├── .env.example            # TODO: Environment template
├── nginx.conf              # TODO: Reverse proxy config
├── backend/
│   └── Dockerfile          # TODO: Backend image
└── frontend/
    └── Dockerfile          # TODO: Frontend image
```

---

## 🏢 Learn from Real Systems

### Phase 6 Case Studies

| Company | Feature | What to Learn |
|---------|---------|---------------|
| ChatGPT | Auth + Chat UI | Session handling, simple UI |
| Perplexity | Search + AI | Clean interface, citations |
| Notion AI | Document-based | RAG + frontend integration |
| Midjourney | Discord bot | Alternative interfaces |
| Hugging Face Spaces | Free hosting | Deployment options |

---

## Project Deliverables

### By End of Phase 6

| Deliverable | Description |
|-------------|-------------|
| ✅ Authentication | JWT-based login/register |
| ✅ User Database | PostgreSQL with SQLAlchemy |
| ✅ Web Frontend | Streamlit/NiceGUI/Reflex |
| ✅ ML Integration | Your model connected to frontend |
| ✅ Docker Deployment | Full-stack in containers |
| ✅ Production Ready | Deployable to cloud |

---

## Resources

### Authentication
| Resource | Type | Description |
|----------|------|-------------|
| FastAPI Security Tutorial | Docs | Official auth guide |
| JWT.io | Tool | Token debugging |
| OAuth2 Simplified | Article | Understand OAuth2 |

### Frontend Frameworks
| Resource | Type | Description |
|----------|------|-------------|
| Streamlit Gallery | Examples | Real apps to learn from |
| NiceGUI Examples | Examples | Code samples |
| Reflex Templates | Examples | Starter templates |
| Gradio Demos | Examples | ML interface examples |

### Database
| Resource | Type | Description |
|----------|------|-------------|
| PostgreSQL Tutorial | Course | Database fundamentals |
| SQLAlchemy Docs | Docs | ORM documentation |
| Alembic Tutorial | Docs | Database migrations |

### Deployment
| Resource | Type | Description |
|----------|------|-------------|
| Render Docs | Docs | Free deployment |
| Railway Docs | Docs | Easy deployment |
| Docker Compose Docs | Docs | Container orchestration |

### Billing (Optional Learning)
| Resource | Type | Description |
|----------|------|-------------|
| Stripe Quickstart | Docs | Payment basics |
| Stripe Python SDK | Library | Integration |
| "Stripe in 100 Seconds" | Video | Quick overview |

---

## FAQ

### Q: Which frontend framework should I choose?
**A:** 
- **Streamlit** if you want the fastest path
- **NiceGUI** if you want clean, production-ready code
- **Reflex** if you want React-like experience
- **Gradio** if you just need an ML demo

### Q: Do I need to learn JavaScript?
**A:** No! All frameworks in this phase are Python-only.

### Q: Which database should I use?
**A:** 
- **SQLite** for development (simpler)
- **PostgreSQL** for production (scalable)

### Q: How do I handle payments?
**A:** Payments are advanced. See the Billing Resources section for optional learning. Start without payments, add later.

---

## Next Steps

After completing Phase 6, you will have:
1. A complete AI SaaS product
2. Users can register, login, and use your AI
3. Real production deployment
4. Portfolio-ready project

**Congratulations! You're now a Senior AI Engineer!** 🎉
