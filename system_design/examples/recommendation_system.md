# System Design: Real-time Recommendation System

> Example system design document for a recommendation system

---

## 1. Problem Statement

**What are we building?**
A real-time recommendation system that provides personalized recommendations for an e-commerce platform with 10 million daily active users.

**Who are the users?**
Online shoppers browsing products on web and mobile apps.

**What is the scale?**
- 10 million DAU
- 100 million products
- 1 billion interactions per day

---

## 2. Requirements

### Functional Requirements
- [ ] FR1: Generate personalized recommendations within 100ms
- [ ] FR2: Support multiple recommendation types (homepage, product page, cart)
- [ ] FR3: Update recommendations based on real-time user behavior
- [ ] FR4: Support A/B testing of recommendation models
- [ ] FR5: Provide recommendation explanations

### Non-Functional Requirements
| Requirement | Target |
|-------------|--------|
| Latency | p99 < 100ms |
| Availability | 99.9% |
| Throughput | 100K requests/second |
| Consistency | Eventual (within minutes) |

### Constraints
- Budget: $100K/month
- Team size: 5 engineers
- Timeline: 6 months

---

## 3. Capacity Estimation

### Traffic Estimation
- Daily Active Users (DAU): 10 million
- Requests per user per day: 50
- Total requests per day: 500 million
- Requests per second (average): 5,800
- Requests per second (peak): 20,000

### Storage Estimation
- User data: 10M users x 1KB = 10 GB
- Product data: 100M products x 10KB = 1 TB
- User interactions: 1B/day x 365 days x 1KB = 365 TB/year
- Model embeddings: 100M products x 1KB = 100 GB

### Bandwidth Estimation
- Request size: 1 KB
- Response size: 10 KB
- Total bandwidth: 200 MB/s (peak)

---

## 4. High-Level Architecture

```
                                    ┌─────────────────┐
                                    │   CDN/Cache     │
                                    │   (CloudFlare)  │
                                    └────────┬────────┘
                                             │
┌────────────┐     ┌────────────┐     ┌──────▼──────┐
│   Web      │     │   Mobile   │     │   Load      │
│   Client   │     │   Client   │     │   Balancer  │
└────────────┘     └────────────┘     └──────┬──────┘
                                             │
                    ┌────────────────────────┼────────────────────────┐
                    │                        │                        │
                    ▼                        ▼                        ▼
           ┌───────────────┐        ┌───────────────┐        ┌───────────────┐
           │ Recommendation│        │   User        │        │   Product     │
           │   Service     │        │   Service     │        │   Service     │
           └───────┬───────┘        └───────┬───────┘        └───────┬───────┘
                   │                        │                        │
                   ▼                        ▼                        ▼
           ┌───────────────┐        ┌───────────────┐        ┌───────────────┐
           │    Feature    │        │    User       │        │   Product     │
           │    Store      │        │    Database   │        │   Database    │
           └───────────────┘        └───────────────┘        └───────────────┘
                   │
                   ▼
           ┌───────────────┐        ┌───────────────┐
           │    Model      │        │   Training    │
           │    Registry   │        │   Pipeline    │
           └───────────────┘        └───────────────┘
```

---

## 5. Component Design

### Component 1: Recommendation Service

**Purpose:**
Generate personalized recommendations using collaborative filtering and content-based methods.

**Technology Choice:**
- FastAPI for serving
- PyTorch for model inference
- Ray Serve for scaling

**Scaling Strategy:**
- Horizontal scaling with auto-scaling
- Model sharding for large models
- GPU inference for real-time

**Alternatives Considered:**
| Option | Pros | Cons |
|--------|------|------|
| TensorFlow Serving | Mature | TensorFlow dependency |
| TorchServe | Native PyTorch | Newer tool |
| Ray Serve | Flexible, Python-native | Less mature |

### Component 2: Feature Store

**Purpose:**
Store and serve features for real-time inference and batch training.

**Technology Choice:**
- Feast for feature store
- Redis for online features
- BigQuery for offline features

**Key Features:**
- User features (preferences, history)
- Item features (category, price, embeddings)
- Context features (time, device, location)

### Component 3: Candidate Generation

**Purpose:**
Quickly filter millions of items to thousands of candidates.

**Technology Choice:**
- Approximate Nearest Neighbor (ANN) search
- FAISS for vector similarity
- Elasticsearch for metadata filtering

**Process:**
1. Generate user embedding from recent behavior
2. ANN search for similar items
3. Filter by business rules (category, price, availability)

### Component 4: Ranking Model

**Purpose:**
Score and rank candidates for final recommendation.

**Technology Choice:**
- Gradient Boosted Trees (XGBoost) for interpretability
- Deep Learning for performance
- Ensemble approach

**Features Used:**
- User-item interaction features
- Item popularity features
- Contextual features

---

## 6. Data Model

### User Interactions

```sql
CREATE TABLE user_interactions (
    user_id BIGINT,
    item_id BIGINT,
    interaction_type VARCHAR(50),  -- view, click, purchase, etc.
    timestamp TIMESTAMP,
    context JSONB,
    PRIMARY KEY (user_id, item_id, timestamp)
);
```

### Product Embeddings

```sql
CREATE TABLE product_embeddings (
    item_id BIGINT PRIMARY KEY,
    embedding VECTOR(128),  -- 128-dim embedding
    last_updated TIMESTAMP
);
```

### Sharding Strategy
- User data: Shard by user_id
- Product data: Shard by item_id
- Interactions: Partition by date, shard by user_id

---

## 7. API Design

### Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| /v1/recommendations | GET | Get recommendations for user |
| /v1/recommendations/{type} | GET | Get typed recommendations |
| /v1/events | POST | Track user event |

### Request/Response

```json
// GET /v1/recommendations?user_id=123&type=homepage&limit=10

{
  "user_id": "123",
  "recommendations": [
    {
      "item_id": "456",
      "score": 0.95,
      "reason": "Similar to items you viewed"
    }
  ],
  "request_id": "abc-123",
  "timestamp": "2024-01-01T00:00:00Z"
}
```

---

## 8. Trade-offs

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Feature Store | Build vs Buy | Buy (Feast) - faster time to market |
| Model Serving | Ray Serve vs TF Serving | Ray Serve - Python-native, flexible |
| Database | SQL vs NoSQL | SQL for consistency, Redis for speed |
| ANN | FAISS vs Annoy | FAISS - better performance at scale |

---

## 9. Scaling Strategy

### Horizontal Scaling
- Service replicas: 20-100 (auto-scaling)
- Feature store: 10 replicas
- Database: Read replicas with sharding

### Caching Strategy
- User recommendations: Redis (5 min TTL)
- Popular items: Redis (1 hour TTL)
- Product data: CDN (1 day TTL)

### Database Scaling
- Read replicas: 5 per shard
- Connection pooling: PgBouncer
- Sharding: 10 shards by user_id

---

## 10. Failure Modes

| Failure | Detection | Recovery |
|---------|-----------|----------|
| Model service down | Health check | Fallback to cached recommendations |
| Feature store down | Health check | Use stale features from cache |
| Database down | Health check | Failover to replica |
| High latency | P99 monitoring | Shed load, return cached results |

---

## 11. Monitoring

### Metrics
- Recommendation latency (p50, p95, p99)
- Recommendation click-through rate
- Model accuracy metrics
- Feature freshness

### Alerts
- Latency p99 > 100ms
- Error rate > 0.1%
- Click-through rate drop > 10%
- Feature store lag > 5 minutes

---

## 12. Summary

**Key Decisions:**
1. Use Feast for feature store to enable real-time + batch features
2. Use Ray Serve for flexible, Python-native model serving
3. Two-stage recommendation: candidate generation + ranking
4. Redis caching for low-latency recommendations

**Trade-offs:**
- Consistency vs latency: Eventual consistency for better latency
- Accuracy vs speed: Approximate search for speed
- Cost vs reliability: Accept some staleness for cost savings

**Next Steps:**
- [ ] Implement feature store
- [ ] Build candidate generation service
- [ ] Train ranking model
- [ ] Set up monitoring

---

## Appendix

### References
- [Netflix Recommendations](https://netflixtechblog.com/)
- [Amazon Recommendations](https://www.amazon.science/)
- [Spotify Recommendations](https://engineering.atspotify.com/)

### Glossary
- **ANN**: Approximate Nearest Neighbor
- **Feature Store**: System for storing and serving ML features
- **Candidate Generation**: First stage of recommendation filtering
