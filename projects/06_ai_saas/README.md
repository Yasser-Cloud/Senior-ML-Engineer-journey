# Project 06: AI SaaS Product

> Transform your ML model into a real AI product with authentication, frontend, and deployment

---

## Overview

| Aspect | Details |
|--------|---------|
| **Duration** | 2 months |
| **Goal** | Production-ready AI SaaS |
| **Stack** | FastAPI + PostgreSQL + Python Frontend |

---

## Features

- ✅ User registration and login (JWT)
- ✅ User database with SQLAlchemy
- ✅ Web frontend (choose: Streamlit / NiceGUI / Reflex)
- ✅ ML model integration
- ✅ Docker deployment
- ✅ Production ready

---

## Project Structure

```
06_ai_saas/
├── backend/                 # FastAPI backend
│   ├── auth/               # Authentication
│   │   ├── jwt_handler.py  # TODO: JWT tokens
│   │   ├── password.py     # TODO: Password hashing
│   │   └── middleware.py   # TODO: Auth middleware
│   ├── users/              # User management
│   │   ├── models.py       # TODO: User model
│   │   ├── routes.py       # TODO: User endpoints
│   │   └── schemas.py      # TODO: Pydantic schemas
│   ├── api/                # Main API
│   │   └── main.py         # TODO: FastAPI app
│   ├── ml/                 # ML integration
│   │   └── predict.py      # TODO: Model inference
│   ├── config.py           # TODO: Configuration
│   └── requirements.txt    # Dependencies
│
├── frontend/               # Choose ONE
│   ├── streamlit_app/      # Option 1: Streamlit
│   │   └── app.py          # TODO: Streamlit app
│   ├── nicegui_app/        # Option 2: NiceGUI
│   │   └── app.py          # TODO: NiceGUI app
│   └── reflex_app/         # Option 3: Reflex
│       └── app.py          # TODO: Reflex app
│
├── database/              # Database
│   ├── schema.sql         # SQL schema
│   ├── models.py          # TODO: SQLAlchemy models
│   └── connection.py      # TODO: DB connection
│
├── tests/                 # Tests
│   ├── test_auth.py       # TODO: Auth tests
│   └── test_api.py        # TODO: API tests
│
├── docker-compose.yml     # Full stack deployment
├── .env.example           # Environment template
└── README.md              # This file
```

---

## Quick Start

### 1. Set up environment
```bash
# Copy environment template
cp .env.example .env

# Edit .env with your settings
```

### 2. Install dependencies
```bash
# Backend
cd backend
pip install -r requirements.txt

# Frontend (choose one)
pip install streamlit  # Option 1
pip install nicegui    # Option 2
pip install reflex     # Option 3
```

### 3. Run database
```bash
docker-compose up -d db
```

### 4. Run backend
```bash
cd backend
python -m uvicorn api.main:app --reload
```

### 5. Run frontend (choose one)
```bash
# Streamlit
cd frontend/streamlit_app
streamlit run app.py

# NiceGUI
cd frontend/nicegui_app
python app.py

# Reflex
cd frontend/reflex_app
reflex run
```

---

## Learning Path

| Week | Focus | Files to Implement |
|------|-------|-------------------|
| 1-2 | Authentication | `backend/auth/*`, `backend/users/*` |
| 3-4 | Frontend | `frontend/*/app.py` |
| 5-6 | Database | `database/*`, `backend/ml/*` |
| 7-8 | Deployment | `docker-compose.yml`, configs |

---

## Frontend Comparison

| Framework | Command | Port | Difficulty |
|-----------|---------|------|------------|
| Streamlit | `streamlit run app.py` | 8501 | ⭐ Easiest |
| NiceGUI | `python app.py` | 8080 | ⭐⭐ Easy |
| Reflex | `reflex run` | 3000 | ⭐⭐⭐ Medium |

---

## API Endpoints (TODO)

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/auth/register` | POST | Register new user |
| `/auth/login` | POST | Login user |
| `/users/me` | GET | Get current user |
| `/predict` | POST | Run ML prediction |
| `/history` | GET | Get user history |

---

## Resources

See [Phase 6 Guide](../../phases/PHASE_6_PRODUCT.md) for detailed tutorials.
