# System Design Document Template

> Use this template for all your system design exercises

---

## 1. Problem Statement

**What are we building?**
[Describe the system in 2-3 sentences]

**Who are the users?**
[Describe the user base]

**What is the scale?**
[Describe expected scale]

---

## 2. Requirements

### Functional Requirements
- [ ] FR1: [Requirement description]
- [ ] FR2: [Requirement description]
- [ ] FR3: [Requirement description]

### Non-Functional Requirements
| Requirement | Target |
|-------------|--------|
| Latency | X ms |
| Availability | X% |
| Throughput | X requests/sec |
| Consistency | Strong/Eventual |

### Constraints
- Budget: $X/month
- Team size: X engineers
- Timeline: X weeks

---

## 3. Capacity Estimation

### Traffic Estimation
- Daily Active Users (DAU): X
- Requests per user per day: X
- Total requests per day: X
- Requests per second (peak): X

### Storage Estimation
- Data per user: X KB
- Total data: X TB
- Growth rate: X GB/month

### Bandwidth Estimation
- Request size: X KB
- Response size: X KB
- Total bandwidth: X Gbps

---

## 4. High-Level Architecture

```
[Insert architecture diagram here]

┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Client    │────▶│  Load       │────▶│   Service   │
│             │     │  Balancer   │     │             │
└─────────────┘     └─────────────┘     └─────────────┘
                                              │
                                              ▼
                                        ┌─────────────┐
                                        │  Database   │
                                        └─────────────┘
```

---

## 5. Component Design

### Component 1: [Name]

**Purpose:**
[What does this component do?]

**Technology Choice:**
[What technology and why?]

**Scaling Strategy:**
[How does it scale?]

**Alternatives Considered:**
| Option | Pros | Cons |
|--------|------|------|
| A | | |
| B | | |

### Component 2: [Name]
[Repeat for each major component]

---

## 6. Data Model

### Database Schema

```sql
CREATE TABLE users (
    id BIGINT PRIMARY KEY,
    name VARCHAR(255),
    email VARCHAR(255),
    created_at TIMESTAMP
);

CREATE TABLE items (
    id BIGINT PRIMARY KEY,
    user_id BIGINT REFERENCES users(id),
    content TEXT,
    created_at TIMESTAMP
);
```

### Sharding Strategy
- Sharding key: [Which column?]
- Number of shards: X
- Rebalancing strategy: [How?]

---

## 7. API Design

### Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| /api/v1/items | GET | List items |
| /api/v1/items | POST | Create item |
| /api/v1/items/{id} | GET | Get item |

### Request/Response

```json
// POST /api/v1/items
{
  "name": "Item name",
  "content": "Item content"
}

// Response
{
  "id": 123,
  "name": "Item name",
  "content": "Item content",
  "created_at": "2024-01-01T00:00:00Z"
}
```

---

## 8. Trade-offs

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Database | PostgreSQL vs MongoDB | Why? |
| Caching | Redis vs Memcached | Why? |
| Queue | Kafka vs SQS | Why? |

---

## 9. Scaling Strategy

### Horizontal Scaling
- Service replicas: X
- Auto-scaling policy: [Describe]

### Caching Strategy
- Cache layers: [Describe]
- Cache invalidation: [Describe]

### Database Scaling
- Read replicas: X
- Sharding: [Describe]

---

## 10. Failure Modes

| Failure | Detection | Recovery |
|---------|-----------|----------|
| Database down | Health check | Failover to replica |
| Cache miss | Timeout | Fetch from DB |
| Service crash | Health check | Auto-restart |

---

## 11. Monitoring

### Metrics
- Request latency (p50, p95, p99)
- Error rate
- Throughput
- Resource utilization

### Alerts
- Latency > X ms
- Error rate > X%
- CPU > X%

---

## 12. Summary

**Key Decisions:**
1. [Decision 1]
2. [Decision 2]
3. [Decision 3]

**Trade-offs:**
- [Trade-off 1]
- [Trade-off 2]

**Next Steps:**
- [ ] [Step 1]
- [ ] [Step 2]

---

## Appendix

### References
- [Link 1]
- [Link 2]

### Glossary
- Term 1: Definition
- Term 2: Definition
