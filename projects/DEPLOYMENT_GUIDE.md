# Deployment Guide

> Practical guide to deploy your ML projects

---

## Overview

| Method | Cost | Difficulty | Best For |
|--------|------|------------|----------|
| Local | Free | ⭐ | Development & Testing |
| Docker Compose | Free | ⭐⭐ | Single-machine deployment |
| Minikube (K8s) | Free | ⭐⭐⭐ | Learning Kubernetes |
| Cloud | Variable | ⭐⭐⭐ | Production scale |

> **See [SERVICES_REFERENCE.md](./cloud/SERVICES_REFERENCE.md) for cloud service options and comparisons**

---

## 1. Local Deployment

### Prerequisites
```bash
# Check Python version
python --version  # 3.9+

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
# or
.\venv\Scripts\activate  # Windows
```

### Project 01: Production ML
```bash
cd projects/01_production_ml

# Install dependencies
pip install -r requirements.txt

# Train model
python train.py --epochs 10

# Start API server
python serve.py
# API available at http://localhost:8000
```

### Project 02: Data Pipeline
```bash
cd projects/02_data_pipeline

# Install dependencies
pip install -r requirements.txt

# Run Spark job
python spark_job.py --input data/ --output output/

# Run Kafka streaming (requires Docker)
python kafka_streaming.py --mode consume --topic ml-events
```

### Project 03: LLM RAG
```bash
cd projects/03_llm_rag_prod

# Install dependencies
pip install -r requirements.txt

# Start Qdrant (vector DB) locally
docker run -p 6333:6333 qdrant/qdrant

# Start API
python src/serve/api.py
# API available at http://localhost:8000
```

---

## 2. Docker Compose Deployment

### Why Docker Compose?
- Reproducible environments
- Easy to share with team
- Production-like setup locally
- Free

### Project 01: Docker Setup

**Create Dockerfile:**
```dockerfile
# TODO: Create your Dockerfile
# Use python:3.10-slim base image
# Install dependencies
# Copy your code
# Set entrypoint

FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["python", "serve.py"]
```

**Create docker-compose.yml:**
```yaml
# TODO: Create your docker-compose.yml
# Define services for your app

version: '3.8'

services:
  api:
    build: .
    ports:
      - "8000:8000"
    volumes:
      - ./models:/app/models
    environment:
      - MODEL_PATH=/app/models/best_model.pt
  
  mlflow:
    image: ghcr.io/mlflow/mlflow:v2.5.0
    ports:
      - "5000:5000"
    volumes:
      - ./mlruns:/mlruns
    command: mlflow server --host 0.0.0.0 --backend-store-uri sqlite:///mlflow.db
```

**Run:**
```bash
# Build and start
docker-compose up --build

# Stop
docker-compose down
```

### Project 02: Docker Setup

**Use existing docker-compose.yml:**
```bash
cd projects/02_data_pipeline

# Start all services (Postgres, Redis, Kafka, Spark)
docker-compose up -d

# Check services
docker-compose ps

# View logs
docker-compose logs -f spark-master
```

### Project 03: Docker Setup

```yaml
# TODO: Create docker-compose.yml for RAG project

version: '3.8'

services:
  qdrant:
    image: qdrant/qdrant
    ports:
      - "6333:6333"
      - "6334:6334"
    volumes:
      - qdrant_data:/qdrant/storage

  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - QDRANT_URL=http://qdrant:6333
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    depends_on:
      - qdrant

volumes:
  qdrant_data:
```

---

## 3. Local Kubernetes (Minikube)

### Why Learn Kubernetes Locally?
- Free practice environment
- Industry-standard skill
- Same concepts apply to cloud
- Prepare for production

### Setup Minikube
```bash
# Install minikube
# macOS: brew install minikube
# Windows: choco install minikube
# Linux: See https://minikube.sigs.k8s.io/docs/start/

# Start cluster
minikube start

# Enable addons
minikube addons enable metrics-server
minikube addons enable dashboard

# Open dashboard
minikube dashboard
```

### Deploy ML Model to Minikube

**Create deployment.yaml:**
```yaml
# TODO: Create Kubernetes deployment

apiVersion: apps/v1
kind: Deployment
metadata:
  name: ml-api
spec:
  replicas: 2
  selector:
    matchLabels:
      app: ml-api
  template:
    metadata:
      labels:
        app: ml-api
    spec:
      containers:
      - name: api
        image: ml-api:latest
        imagePullPolicy: Never  # For local images
        ports:
        - containerPort: 8000
        resources:
          requests:
            memory: "256Mi"
            cpu: "250m"
          limits:
            memory: "512Mi"
            cpu: "500m"
---
apiVersion: v1
kind: Service
metadata:
  name: ml-api-service
spec:
  type: NodePort
  selector:
    app: ml-api
  ports:
  - port: 8000
    targetPort: 8000
    nodePort: 30080
```

**Deploy:**
```bash
# Build Docker image
docker build -t ml-api:latest .

# Deploy to minikube
kubectl apply -f deployment.yaml

# Check status
kubectl get pods
kubectl get services

# Access service
minikube service ml-api-service
```

---

## 4. Cloud Deployment (Overview)

> **For detailed cloud service options, see [SERVICES_REFERENCE.md](./cloud/SERVICES_REFERENCE.md)**

### Free Cloud Credits
| Provider | Free Credits | Sign Up |
|----------|--------------|---------|
| GCP | $300 (90 days) + always free | [cloud.google.com/free](https://cloud.google.com/free) |
| AWS | 12 months free tier | [aws.amazon.com/free](https://aws.amazon.com/free) |
| Azure | $200 (30 days) + 12 months free | [azure.microsoft.com/free](https://azure.microsoft.com/free) |

### Quick Cloud Deploy Options

**Option 1: Hugging Face Spaces (Free, Easiest)**
```bash
# For ML models with Gradio interface
# 1. Create account at huggingface.co
# 2. Create new Space
# 3. Upload your model and app.py
# 4. Get free URL: https://your-username-your-space.hf.space
```

**Option 2: Render.com (Free Tier)**
```bash
# For web services and APIs
# 1. Connect GitHub repo
# 2. Set build command: pip install -r requirements.txt
# 3. Set start command: python serve.py
# 4. Get free URL: https://your-app.onrender.com
```

**Option 3: Railway.app ($5 free/month)**
```bash
# For full-stack apps with databases
# 1. Connect GitHub repo
# 2. Add PostgreSQL, Redis as needed
# 3. Deploy with one click
```

---

## 5. MLflow Setup

### Local MLflow
```bash
# Start MLflow server
mlflow server \
    --host 0.0.0.0 \
    --port 5000 \
    --backend-store-uri sqlite:///mlflow.db \
    --default-artifact-root ./mlruns

# Access UI at http://localhost:5000
```

### Docker MLflow
```yaml
# Add to docker-compose.yml
mlflow:
  image: ghcr.io/mlflow/mlflow:v2.5.0
  ports:
    - "5000:5000"
  volumes:
    - ./mlruns:/mlruns
  command: mlflow server --host 0.0.0.0 --backend-store-uri sqlite:///mlflow.db
```

---

## 6. Monitoring Setup

### Local Prometheus + Grafana
```yaml
# Add to docker-compose.yml
prometheus:
  image: prom/prometheus
  ports:
    - "9090:9090"
  volumes:
    - ./prometheus.yml:/etc/prometheus/prometheus.yml

grafana:
  image: grafana/grafana
  ports:
    - "3000:3000"
  environment:
    - GF_SECURITY_ADMIN_PASSWORD=admin
```

---

## 7. Checklist Before Deployment

### Security
- [ ] No hardcoded secrets in code
- [ ] Environment variables for sensitive data
- [ ] `.env` in `.gitignore`
- [ ] API keys stored securely

### Performance
- [ ] Model size optimized
- [ ] Batch inference implemented
- [ ] Caching configured
- [ ] Resource limits set

### Reliability
- [ ] Health check endpoints
- [ ] Graceful shutdown handling
- [ ] Error logging
- [ ] Monitoring alerts

---

## Quick Reference Commands

```bash
# Docker
docker build -t my-app .
docker run -p 8000:8000 my-app
docker-compose up -d
docker-compose logs -f

# Kubernetes
kubectl apply -f deployment.yaml
kubectl get pods
kubectl logs <pod-name>
kubectl port-forward svc/my-service 8000:8000

# MLflow
mlflow server --host 0.0.0.0 --port 5000
mlflow ui  # Alternative command
```

---

## Next Steps

1. **Start with local deployment** to validate your project works
2. **Add Docker** for reproducibility
3. **Try Minikube** to learn Kubernetes concepts
4. **Explore cloud options** when ready for production

> **For cloud service comparisons, free tier limits, and cost estimates, see [SERVICES_REFERENCE.md](./cloud/SERVICES_REFERENCE.md)**
