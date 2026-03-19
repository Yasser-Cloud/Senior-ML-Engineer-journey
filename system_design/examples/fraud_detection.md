# System Design: Fraud Detection System

> Real-time fraud detection for financial transactions

---

## 1. Problem Statement

**What are we building?**
A real-time fraud detection system that identifies fraudulent transactions within 100ms for a financial services company processing 1 million transactions per day.

**Who are the users?**
- Fraud analysts reviewing flagged transactions
- Operations team managing the system
- Business stakeholders monitoring fraud rates

**What is the scale?**
- 1 million transactions per day
- 1,000 transactions per second peak
- 0.1% fraud rate (1,000 fraudulent transactions per day)

---

## 2. Requirements

### Functional Requirements
- [ ] Detect fraud in real-time (< 100ms latency)
- [ ] Score every transaction with fraud probability
- [ ] Allow manual review of flagged transactions
- [ ] Update model based on confirmed fraud cases
- [ ] Provide explainability for fraud predictions

### Non-Functional Requirements
| Requirement | Target |
|-------------|--------|
| Latency | p99 < 100ms |
| Availability | 99.99% |
| Throughput | 10,000 tx/sec |
| Accuracy | 95% recall, 90% precision |

### Constraints
- Regulatory compliance required
- Cannot store PII indefinitely
- Must provide audit trail

---

## 3. Architecture

```
┌─────────────┐
│  Payment    │
│  Gateway    │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────────────────────────────┐
│                    API GATEWAY                          │
│                 (Rate Limiting, Auth)                   │
└────────────────────────┬────────────────────────────────┘
                         │
         ┌───────────────┼───────────────┐
         ▼               ▼               ▼
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│ Transaction │  │   Feature   │  │    Fraud    │
│   Service   │  │   Store     │  │   Service   │
└─────────────┘  └─────────────┘  └─────────────┘
       │               │               │
       ▼               ▼               ▼
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│   Kafka     │  │    Redis    │  │   ML Model  │
│   Stream    │  │   (Cache)   │  │   (PyTorch) │
└─────────────┘  └─────────────┘  └─────────────┘
       │
       ▼
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│   Spark     │  │   Training  │  │  Monitoring │
│  Streaming  │──│  Pipeline   │  │  Dashboard  │
└─────────────┘  └─────────────┘  └─────────────┘
```

---

## 4. Key Components

### Feature Store
- Real-time features: Last 10 transactions, velocity, location
- Batch features: User profile, historical patterns
- Context features: Device, IP, time of day

### Model Serving
- Gradient Boosted Trees for speed
- Neural network for accuracy
- Ensemble approach

### Streaming Pipeline
- Kafka for event ingestion
- Spark Streaming for real-time processing
- Feature computation in real-time

---

## 5. Data Model

```sql
CREATE TABLE transactions (
    transaction_id UUID PRIMARY KEY,
    user_id UUID,
    amount DECIMAL(10, 2),
    merchant_id UUID,
    timestamp TIMESTAMP,
    location GEOGRAPHY,
    device_id UUID,
    fraud_score FLOAT,
    is_fraud BOOLEAN,
    created_at TIMESTAMP
);

CREATE TABLE user_features (
    user_id UUID PRIMARY KEY,
    avg_transaction_amount DECIMAL(10, 2),
    transaction_count_24h INT,
    last_transaction_timestamp TIMESTAMP,
    risk_score FLOAT,
    updated_at TIMESTAMP
);
```

---

## 6. API Design

| Endpoint | Method | Description |
|----------|--------|-------------|
| /transactions | POST | Submit transaction for scoring |
| /transactions/{id} | GET | Get transaction details |
| /alerts | GET | List flagged transactions |
| /alerts/{id}/review | POST | Submit review decision |

---

## 7. Trade-offs

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Streaming vs Batch | Streaming | Real-time requirement |
| Model Type | GBT + NN | Balance speed and accuracy |
| Feature Store | Build | Custom features needed |
| Database | PostgreSQL + Redis | OLTP + Caching |

---

## 8. Scaling Strategy

- Horizontal scaling: 10 fraud service instances
- Caching: Redis for user features
- Database: Read replicas + partitioning
- Kafka: 12 partitions for parallelism

---

## 9. Monitoring

| Metric | Threshold |
|--------|-----------|
| Latency p99 | < 100ms |
| Fraud Detection Rate | > 95% |
| False Positive Rate | < 10% |
| System Availability | > 99.99% |

---

## 10. Summary

**Key Decisions:**
1. Real-time streaming architecture
2. Ensemble model approach
3. Custom feature store for velocity features
4. Explainability built into predictions

**Next Steps:**
- [ ] Implement feature store
- [ ] Train initial model
- [ ] Build streaming pipeline
- [ ] Create monitoring dashboard
