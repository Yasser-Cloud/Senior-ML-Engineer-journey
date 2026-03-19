# Cloud Services Reference

> Quick reference for cloud deployment options

---

## Quick Navigation

| Need | Recommended | Free Tier |
|------|-------------|-----------|
| Host a model | Hugging Face Spaces | ✅ Free |
| API deployment | Render / Railway | ✅ Free tier |
| Vector database | Pinecone / Qdrant Cloud | ✅ Free tier |
| Full ML platform | GCP Vertex AI | $300 credit |
| Training GPUs | AWS SageMaker | $300 credit |

---

## 1. Free Credits Available

| Provider | Free Credits | Duration | Sign Up |
|----------|--------------|----------|---------|
| **GCP** | $300 + always free | 90 days | [Link](https://cloud.google.com/free) |
| **AWS** | 12 months free tier | 12 months | [Link](https://aws.amazon.com/free) |
| **Azure** | $200 + 12 months free | 30 days | [Link](https://azure.microsoft.com/free) |
| **Oracle Cloud** | $300 + always free | 30 days | [Link](https://www.oracle.com/cloud/free) |
| **Hugging Face** | $0.10 free compute | Ongoing | [Link](https://huggingface.co) |

---

## 2. ML Platform Services

### AWS
| Service | Purpose | Free Tier | Use Case |
|---------|---------|-----------|----------|
| SageMaker | ML platform | 2 months free | Training, deployment |
| Lambda | Serverless | 1M requests/month | Light inference |
| ECS/EKS | Containers | 12 months | Container orchestration |
| S3 | Storage | 5GB | Data, models |
| RDS | Database | 750 hours/month | Metadata |

### GCP
| Service | Purpose | Free Tier | Use Case |
|---------|---------|-----------|----------|
| Vertex AI | ML platform | $300 credit | Training, deployment |
| Cloud Run | Serverless | 2M requests/month | API hosting |
| BigQuery | Data warehouse | 10GB storage | Data analysis |
| Cloud Storage | Storage | 5GB | Data, models |
| GKE | Kubernetes | $74 credit | Container orchestration |

### Azure
| Service | Purpose | Free Tier | Use Case |
|---------|---------|-----------|----------|
| ML Studio | ML platform | Free tier | Training, deployment |
| Functions | Serverless | 1M requests/month | Light inference |
| Container Apps | Containers | Free tier | API hosting |
| Blob Storage | Storage | 5GB | Data, models |
| Cosmos DB | Database | 400 RU/s free | Metadata |

---

## 3. Alternative Hosting (Free-Friendly)

### Model Hosting
| Service | Free Tier | GPU | Best For |
|---------|-----------|-----|----------|
| **Hugging Face Spaces** | ✅ Free | CPU (GPU paid) | Gradio/Streamlit apps |
| **RunPod** | $0.10 credit | ✅ | GPU inference |
| **Lambda Labs** | No free tier | ✅ | Cheap GPU |
| **Vast.ai** | No free tier | ✅ | Cheapest GPU |

### Web Services
| Service | Free Tier | Limits | Best For |
|---------|-----------|--------|----------|
| **Render** | ✅ Free | 750 hours/month | APIs, web apps |
| **Railway** | $5/month free | 500 hours | Full-stack apps |
| **Fly.io** | ✅ Free | 3 VMs | Docker deployments |
| **Vercel** | ✅ Free | 100GB bandwidth | Frontend apps |
| **Koyeb** | ✅ Free | 1 instance | Docker apps |

### Databases
| Service | Free Tier | Type | Best For |
|---------|-----------|------|----------|
| **Supabase** | ✅ Free | Postgres + Auth | Full-stack apps |
| **PlanetScale** | ✅ Free | MySQL | Scalable DB |
| **Neon** | ✅ Free | Postgres | Serverless DB |
| **Upstash** | ✅ Free | Redis | Caching |
| **MongoDB Atlas** | ✅ Free | MongoDB | NoSQL |

---

## 4. Vector Databases (RAG)

| Service | Free Tier | Storage | Best For |
|---------|-----------|---------|----------|
| **Pinecone** | ✅ Free | 1 index, 100k vectors | Production RAG |
| **Qdrant Cloud** | ✅ Free | 1GB | Production RAG |
| **Weaviate Cloud** | ✅ Free | 10k objects | Production RAG |
| **Chroma** | Self-hosted | Unlimited | Local development |
| **Milvus** | Self-hosted | Unlimited | Large scale |

**Recommendation:** Use local Qdrant/Chroma for development, Pinecone for production.

---

## 5. LLM APIs

### Free Tiers
| Provider | Free Tier | Models | Best For |
|----------|-----------|--------|----------|
| **OpenAI** | $5 credit (new) | GPT-3.5, GPT-4 | General purpose |
| **Anthropic** | $5 credit (new) | Claude | Long context |
| **Groq** | ✅ Free | Llama, Mixtral | Fast inference |
| **Together AI** | $25 credit | Open source models | Cost-effective |
| **Hugging Face** | ✅ Free tier | Many models | Open source |

### Pricing Comparison (per 1M tokens)
| Model | Input | Output | Notes |
|-------|-------|--------|-------|
| GPT-3.5-Turbo | $0.50 | $1.50 | Fast, cheap |
| GPT-4-Turbo | $10.00 | $30.00 | Best quality |
| Claude 3 Haiku | $0.25 | $1.25 | Cheapest |
| Claude 3 Sonnet | $3.00 | $15.00 | Balanced |
| Groq (Llama) | FREE | FREE | Limited |

---

## 6. Cost Estimates

### Project 01: Production ML API
| Platform | Monthly Cost | Specs |
|----------|--------------|-------|
| Local | $0 | Your machine |
| Render Free | $0 | 512MB RAM, shared CPU |
| Render Pro | $7/month | 2GB RAM, 1 CPU |
| AWS ECS | ~$20/month | 1 vCPU, 2GB RAM |
| GCP Cloud Run | ~$15/month | Pay per request |

### Project 02: Data Pipeline
| Platform | Monthly Cost | Notes |
|----------|--------------|-------|
| Local | $0 | Limited by your machine |
| GCP BigQuery | Free tier | 10GB storage, 1TB queries |
| AWS Glue | Pay per use | ~$0.44/hour |
| Azure Data Factory | Free tier | 1000 runs/month |

### Project 03: LLM RAG System
| Component | Monthly Cost | Notes |
|-----------|--------------|-------|
| Vector DB (Pinecone Free) | $0 | 100k vectors |
| LLM API (GPT-3.5) | ~$10-50 | Depends on usage |
| Hosting (Render Free) | $0 | Basic API |
| Total | $10-50/month | |

### Training LLMs (Hourly GPU Costs)
| GPU | AWS | GCP | Lambda Labs |
|-----|-----|-----|-------------|
| T4 | $0.52/hr | $0.35/hr | $0.50/hr |
| A10G | $1.22/hr | $1.10/hr | $0.60/hr |
| V100 | $3.06/hr | $2.48/hr | $0.50/hr |
| A100 | $4.51/hr | $3.67/hr | $1.10/hr |

---

## 7. Architecture by Project

### Project 01: ML API
```
Recommended (Free): Local → Docker → Render Free Tier
Recommended (Production): Docker → AWS ECS or GCP Cloud Run
```

### Project 02: Data Pipeline
```
Recommended (Free): Local Spark + Local Kafka → Docker Compose
Recommended (Production): GCP BigQuery + Cloud Composer or AWS Glue
```

### Project 03: LLM RAG
```
Recommended (Free): Local Qdrant + OpenAI API + Render Free
Recommended (Production): Pinecone + OpenAI/Anthropic + AWS ECS
```

### Project 04: System Design
```
This is documentation-only, no deployment needed
Use for interview preparation
```

---

## 8. When to Use What

### Use Local When:
- Learning and development
- Testing new features
- No budget for cloud
- Data is sensitive

### Use Docker When:
- Need reproducibility
- Sharing with team
- Preparing for production
- Running multiple services

### Use Cloud When:
- Production deployment
- Need scalability
- Team collaboration
- GPU training required

---

## 9. Quick Decision Guide

```
┌─────────────────────────────────────────────────────────────┐
│                     What do you need?                        │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
              ┌───────────────────────────────┐
              │  Just host a simple API?       │
              │  → Render.com (Free)           │
              │  → Railway.app ($5 free)       │
              └───────────────────────────────┘
                              │
                              ▼
              ┌───────────────────────────────┐
              │  Host a ML model with UI?      │
              │  → Hugging Face Spaces (Free)  │
              └───────────────────────────────┘
                              │
                              ▼
              ┌───────────────────────────────┐
              │  Need vector database?         │
              │  → Local: Qdrant/Chroma        │
              │  → Cloud: Pinecone (Free tier) │
              └───────────────────────────────┘
                              │
                              ▼
              ┌───────────────────────────────┐
              │  Need GPU for training?        │
              │  → Google Colab (Free)         │
              │  → Lambda Labs (Cheapest)      │
              │  → AWS/GCP (Free credits)      │
              └───────────────────────────────┘
                              │
                              ▼
              ┌───────────────────────────────┐
              │  Production ML system?         │
              │  → AWS SageMaker               │
              │  → GCP Vertex AI               │
              │  → Azure ML Studio             │
              └───────────────────────────────┘
```

---

## 10. Useful Links

### Documentation
- [AWS ML Documentation](https://docs.aws.amazon.com/machine-learning/)
- [GCP Vertex AI Docs](https://cloud.google.com/vertex-ai/docs)
- [Azure ML Docs](https://docs.microsoft.com/azure/machine-learning/)

### Cost Calculators
- [AWS Pricing Calculator](https://calculator.aws/)
- [GCP Pricing Calculator](https://cloud.google.com/products/calculator)
- [Azure Pricing Calculator](https://azure.microsoft.com/pricing/calculator/)

### Learning Resources
- [AWS Free Tier Guide](https://aws.amazon.com/free/free-tier-faqs/)
- [GCP Free Program](https://cloud.google.com/free/docs/gcp-free-tier)
- [Azure Free Account FAQ](https://azure.microsoft.com/free/free-account-faq/)

---

> **For step-by-step deployment instructions, see [DEPLOYMENT_GUIDE.md](../DEPLOYMENT_GUIDE.md)**
