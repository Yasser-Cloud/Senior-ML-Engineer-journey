# Product Engineering Resources

> Curated resources for building AI products

---

## Authentication

### Tutorials
| Resource | Type | Description |
|----------|------|-------------|
| [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/) | Docs | Official security tutorial |
| [JWT.io](https://jwt.io) | Tool | Debug JWT tokens |
| [OAuth2 Simplified](https://www.digitalocean.com/community/tutorials/an-introduction-to-oauth-2) | Article | Understand OAuth2 |

### Videos
| Resource | Duration | Platform |
|----------|----------|----------|
| "FastAPI JWT Authentication" | ~30 min | YouTube |
| "OAuth2 in 5 Minutes" | ~5 min | YouTube |
| ArjanCodes - FastAPI Auth | ~45 min | YouTube |

### Code Examples
| Resource | Link |
|----------|------|
| Full FastAPI Auth Example | GitHub: tiangolo/full-stack-fastapi-postgresql |
| JWT Best Practices | Auth0 Blog |

---

## Frontend Frameworks

### Streamlit
| Resource | Type | Link |
|----------|------|------|
| Official Documentation | Docs | [docs.streamlit.io](https://docs.streamlit.io) |
| Streamlit Gallery | Examples | [streamlit.io/gallery](https://streamlit.io/gallery) |
| 30 Days of Streamlit | Course | Free on their site |
| Streamlit Cheatsheet | Reference | GitHub |

**Recommended Videos:**
- "Streamlit in 10 Minutes" - YouTube
- "Build AI Apps with Streamlit" - YouTube

### NiceGUI
| Resource | Type | Link |
|----------|------|------|
| Official Documentation | Docs | [nicegui.io](https://nicegui.io) |
| Examples Repository | Code | GitHub: zauberzeug/nicegui |
| NiceGUI Tutorial | Guide | Their documentation |

**Recommended Videos:**
- "NiceGUI Introduction" - YouTube
- "Build Web Apps with Python (No JS)" - YouTube

### Reflex
| Resource | Type | Link |
|----------|------|------|
| Official Documentation | Docs | [reflex.dev/docs](https://reflex.dev/docs) |
| Reflex Templates | Examples | Their site |
| Reflex Blog | Tutorials | Their site |

**Recommended Videos:**
- "Reflex in 100 Seconds" - YouTube
- "Build Full-Stack Python Apps" - YouTube

### Gradio
| Resource | Type | Link |
|----------|------|------|
| Official Documentation | Docs | [gradio.app/docs](https://gradio.app/docs) |
| Hugging Face Spaces | Deploy | Free hosting |
| Gradio Examples | Code | Their GitHub |

**Recommended Videos:**
- "Gradio Quickstart" - YouTube
- "Deploy ML Models with Gradio" - YouTube

---

## Database

### PostgreSQL
| Resource | Type | Link |
|----------|------|------|
| PostgreSQL Tutorial | Course | [postgresqltutorial.com](https://www.postgresqltutorial.com) |
| FreeCodeCamp PostgreSQL | Video | YouTube (~4 hours) |
| PostgreSQL Docs | Docs | Official documentation |

### SQLAlchemy
| Resource | Type | Link |
|----------|------|------|
| SQLAlchemy Documentation | Docs | [docs.sqlalchemy.org](https://docs.sqlalchemy.org) |
| FastAPI SQLAlchemy | Tutorial | FastAPI docs |
| SQLAlchemy 2.0 Changes | Guide | Their migration guide |

### Alembic (Migrations)
| Resource | Type | Description |
|----------|------|-------------|
| Alembic Documentation | Docs | Database migrations |
| FastAPI + Alembic | Tutorial | Integration guide |

---

## Deployment

### Docker
| Resource | Type | Link |
|----------|------|------|
| Docker Documentation | Docs | [docs.docker.com](https://docs.docker.com) |
| Docker Compose Guide | Tutorial | Official docs |
| Docker for Python | Guide | Real Python |

### Free Hosting Options
| Platform | Free Tier | Best For |
|----------|-----------|----------|
| Render | ✅ Free | APIs, Web Apps |
| Railway | $5/month free | Full-stack apps |
| Fly.io | ✅ Free | Docker containers |
| Hugging Face Spaces | ✅ Free | ML demos (Gradio) |
| Streamlit Cloud | ✅ Free | Streamlit apps |

### Video Tutorials
| Resource | Duration | Platform |
|----------|----------|----------|
| "Docker in 100 Seconds" | ~2 min | YouTube |
| "Deploy FastAPI to Render" | ~10 min | YouTube |
| "Docker Compose for Python" | ~20 min | YouTube |

---

## Billing (Optional Learning)

### Stripe Resources
| Resource | Type | Description |
|----------|------|-------------|
| Stripe Quickstart | Docs | Payment basics |
| Stripe Python SDK | Library | Integration |
| "Stripe in 100 Seconds" | Video | Quick overview |
| FastAPI + Stripe | Tutorial | Blog articles |

### Billing Concepts
| Concept | Description |
|---------|-------------|
| Subscriptions | Recurring payments |
| Usage-based billing | Pay per API call |
| Webhooks | Payment events |
| Customer Portal | Self-service billing |

---

## Additional Learning

### System Design for Products
| Resource | Type | Link |
|----------|------|------|
| "Designing Data-Intensive Apps" | Book | Martin Kleppmann |
| System Design Primer | GitHub | donnemartin/system-design-primer |
| Gaurav Sen - System Design | YouTube | Channel |

### Security Best Practices
| Topic | Resource |
|-------|----------|
| OWASP Top 10 | owasp.org |
| Python Security | Python docs |
| JWT Security | Auth0 blog |

### Performance
| Topic | Resource |
|-------|----------|
| Python Performance | Real Python |
| Database Indexing | PostgreSQL docs |
| Caching Strategies | Redis docs |

---

## Practice Projects

### Beginner
- [ ] Simple login page (no database)
- [ ] Streamlit app with hard-coded users
- [ ] Dockerize a simple FastAPI app

### Intermediate
- [ ] Full authentication with JWT
- [ ] PostgreSQL + SQLAlchemy
- [ ] Deploy to Render/Railway

### Advanced
- [ ] Multi-tenant application
- [ ] Real-time features (WebSockets)
- [ ] Stripe subscription integration

---

## Community & Support

### Communities
| Platform | Community |
|----------|-----------|
| Discord | Streamlit, Reflex |
| Reddit | r/fastapi, r/python |
| Stack Overflow | Tag: fastapi, streamlit |

### Newsletters
| Newsletter | Focus |
|------------|-------|
| Python Weekly | Python ecosystem |
| FastAPI News | Framework updates |

---

## Quick Reference

### Common Commands
```bash
# Run FastAPI
uvicorn main:app --reload

# Run Streamlit
streamlit run app.py

# Run NiceGUI
python app.py

# Run Reflex
reflex run

# Run Docker Compose
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all
docker-compose down
```

### Environment Variables
```bash
# .env file
DATABASE_URL=postgresql://...
SECRET_KEY=your-secret
API_URL=http://localhost:8000
```

### Debugging
```bash
# Check JWT token
# Go to jwt.io and paste your token

# Check database connection
psql $DATABASE_URL

# Check API health
curl http://localhost:8000/health
```
