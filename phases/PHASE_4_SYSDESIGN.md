# Phase 4: System Design with Udemy Bootcamp

> Master system design thinking for ML systems at scale

**Duration:** 2 months (10 weeks)
**Primary Resource:** Udemy System Design Bootcamp (you own this)
**Difficulty:** Intermediate-Advanced

---

## Learning Objectives

By the end of this phase, you will be able to:

- [ ] Design scalable distributed systems
- [ ] Apply ML-specific design patterns
- [ ] Make architectural trade-offs
- [ ] Communicate system designs effectively
- [ ] Pass system design interviews

---

## Prerequisites Check

Before starting, ensure you have:

- [ ] Completed Phases 1-3
- [ ] Understanding of ML systems
- [ ] Basic distributed systems knowledge
- [ ] Udemy Bootcamp access

---

## Learn from Real Systems

As you progress through this phase, study how top companies solved scale challenges:

| Company | What You'll Learn | Key Result |
|---------|------------------|------------|
| **Instagram** | Scaling to 2B users | Feed ranking at scale |
| **Twitter/X** | Real-time systems | 300M+ requests/second |
| **Netflix** | Global streaming | 99.9% availability |
| **Uber** | Real-time ML infrastructure | Millisecond latency |

**Why This Matters:** These companies solved the exact scaling problems you'll face. Understanding their decisions will help you in interviews and real projects.

See detailed case studies in:
- [Recommendations](../system_design/case_studies/recommendations.md)
- [Fraud Detection](../system_design/case_studies/fraud_detection.md)
- [All Case Studies](../system_design/case_studies/README.md)

---

## Course Structure

### Udemy Bootcamp Sections

1. **Fundamentals**
   - Scalability basics
   - Load balancing
   - Caching strategies
   - Database scaling

2. **Core Patterns**
   - Consistent hashing
   - Message queues
   - Microservices
   - CAP theorem

3. **Case Studies**
   - Design Instagram
   - Design Twitter
   - Design YouTube
   - Design Uber

4. **ML-Specific**
   - Feature stores
   - Model serving
   - A/B testing
   - Real-time ML

---

## Weekly Schedule

### Week 1-2: System Design Fundamentals

**Goals:**
- Understand scalability concepts
- Learn load balancing strategies
- Master caching patterns

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Scalability basics | 2h | Udemy Section 1 |
| Wed | Load balancing | 2h | Udemy Section 2 |
| Fri | Caching strategies | 2h | Udemy Section 3 |
| Sat | Practice problems | 4h | Your practice |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Key Concepts:**
- Vertical vs horizontal scaling
- Load balancer algorithms (round robin, least connections, IP hash)
- Caching strategies (read-through, write-through, write-back)
- Cache invalidation

**Deliverables:**
- [ ] Understand scalability fundamentals
- [ ] Know load balancing strategies
- [ ] Understand caching patterns

---

### Real-World Example: Twitter's Scaling Journey

**Problem:** Scale from millions to billions of tweets with real-time feed updates.

**Solution:**
- Horizontal scaling with sharding
- Intelligent caching layers
- Load balancing across data centers

**Results:**
- 300M+ requests per second
- Global availability
- Real-time feed updates

**What You'll Learn:** How to think about scaling from first principles.

---

### Week 3-4: Database and Distributed Systems

**Goals:**
- Understand database scaling
- Learn distributed systems concepts
- Master CAP theorem

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Database scaling | 2h | Udemy Section 4 |
| Wed | Sharding strategies | 2h | Your study |
| Fri | CAP theorem | 2h | Udemy Section 5 |
| Sat | Practice problems | 4h | Your practice |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Key Concepts:**
- SQL vs NoSQL trade-offs
- Database sharding
- Replication strategies
- CAP theorem and consistency models

**Deliverables:**
- [ ] Understand database scaling
- [ ] Know sharding strategies
- [ ] Understand CAP theorem

---

### Real-World Example: Uber's Database Architecture

**Problem:** Handle millions of real-time location updates with high availability.

**Solution:** Schemaless database with sharding and custom consistency model.

**Results:**
- 1000x write capacity improvement
- Sub-second latency for rider-driver matching
- Global availability

**What You'll Learn:** Database trade-offs at scale.

---

### Week 5-6: Design Patterns and Case Studies

**Goals:**
- Learn common design patterns
- Study real-world architectures
- Practice design exercises

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Message queues | 2h | Udemy Section 6 |
| Wed | Microservices | 2h | Udemy Section 7 |
| Fri | Case study 1 | 2h | Design Instagram |
| Sat | Case study 2 | 4h | Design Twitter |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Key Concepts:**
- Message queue patterns
- Microservices architecture
- API gateway pattern
- Service discovery

**Deliverables:**
- [ ] Understand design patterns
- [ ] Complete case studies
- [ ] Practice design exercises

---

### Week 7-8: ML System Design

**Goals:**
- Apply system design to ML
- Learn ML-specific patterns
- Design ML systems end-to-end

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | ML system design intro | 2h | Chip Huyen repo |
| Wed | Feature stores | 2h | Feast docs |
| Fri | Model serving patterns | 2h | Your study |
| Sat | Design ML system | 4h | Your design |
| Sun | Review and plan | 1h | Update TRACKING.md |

**ML Design Components:**
```
1. Problem Definition
   - Business goal
   - Success metrics
   - Constraints

2. Data Pipeline
   - Data sources
   - Feature engineering
   - Data versioning

3. Model
   - Model selection
   - Training strategy
   - Evaluation

4. Infrastructure
   - Compute requirements
   - Storage
   - Networking

5. Production
   - Deployment strategy
   - Monitoring
   - Retraining
```

**Key Concepts:**
- Feature stores
- Model serving architectures
- A/B testing frameworks
- Real-time vs batch prediction

**Deliverables:**
- [ ] Understand ML design patterns
- [ ] Complete ML system design
- [ ] Document architecture decisions

---

### Week 9-10: Practice and Mock Interviews

**Goals:**
- Complete design portfolio
- Practice mock interviews
- Refine communication skills

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Design document 1 | 2h | Recommendation System |
| Wed | Design document 2 | 2h | Fraud Detection |
| Fri | Design document 3 | 2h | LLM RAG System |
| Sat | Mock interviews | 4h | With friends |
| Sun | Phase retrospective | 1h | Update TRACKING.md |

---

## Design Document Template

For each design, follow this structure:

```markdown
# System Design: [System Name]

## 1. Problem Statement
- What are we building?
- Who are the users?
- What is the scale?

## 2. Requirements
### Functional
- [ ] Requirement 1
- [ ] Requirement 2

### Non-Functional
- Latency: X ms
- Availability: X%
- Throughput: X requests/second

## 3. Capacity Estimation
- Users: X million
- Storage: X TB
- Bandwidth: X GB/s

## 4. High-Level Design
[Architecture diagram]

## 5. Component Design
### Component 1
- Purpose
- Technology choice
- Scaling strategy

### Component 2
- Purpose
- Technology choice
- Scaling strategy

## 6. Data Model
[Database schema]

## 7. Trade-offs
| Decision | Pros | Cons |
|----------|------|------|
| Choice 1 | | |
| Choice 2 | | |

## 8. Scaling Strategy
- Horizontal scaling
- Caching
- Sharding

## 9. Failure Modes
- What can go wrong?
- How to handle it?

## 10. Summary
Key decisions and rationale.
```

---

## Project Requirements

Complete the project in `projects/04_recommendation/`:

### Design Documents Required

| # | System | Status |
|---|--------|--------|
| 1 | Recommendation System | [ ] |
| 2 | Fraud Detection System | [ ] |
| 3 | LLM RAG System | [ ] |
| 4 | Real-time Analytics | [ ] |
| 5 | Your Choice | [ ] |

### Minimum Requirements
- [ ] 5 design documents completed
- [ ] Architecture diagrams included
- [ ] Trade-offs documented

### Stretch Goals
- [ ] ADRs (Architecture Decision Records) written
- [ ] Mock interviews passed
- [ ] Blog post on one design

---

## Key Technologies to Understand

| Technology | Purpose | When to Use |
|------------|---------|-------------|
| Load Balancer | Distribute traffic | High traffic systems |
| Cache (Redis/Memcached) | Fast data access | Read-heavy systems |
| Message Queue (Kafka/SQS) | Async processing | Decoupling services |
| Database (PostgreSQL/MongoDB) | Data storage | All systems |
| Search (Elasticsearch) | Full-text search | Search features |
| Feature Store (Feast) | ML features | ML systems |

---

## Common Interview Questions

### General
1. Design a URL shortener
2. Design a rate limiter
3. Design a chat system
4. Design a notification system
5. Design a news feed

### ML-Specific
1. Design a recommendation system
2. Design a fraud detection system
3. Design a search ranking system
4. Design an LLM-powered chatbot
5. Design a real-time ML pipeline

---

## Assessment Criteria

You are ready for Phase 5 when you can:

- [ ] Design a system end-to-end in 45 minutes
- [ ] Explain trade-offs clearly
- [ ] Handle follow-up questions
- [ ] Draw clean architecture diagrams
- [ ] Estimate capacity accurately

---

## Resources

### Primary
- [Udemy System Design Bootcamp](https://www.udemy.com/course/the-bigtech-system-design-interview-bootcamp/)
- [System Design Primer](https://github.com/donnemartin/system-design-primer)

### ML-Specific
- [ML Systems Design](https://github.com/chiphuyen/machine-learning-systems-design)
- [Feature Store Guide](https://www.featurestore.org/)

### Practice
- [System Design Interview](https://www.tryexponent.com/topics/system-design)
- [Pramp](https://www.pramp.com/)

---

## Next Steps

After completing this phase:

1. **Update TRACKING.md** - Mark all items complete
2. **Schedule mock interviews** - Test your skills
3. **Start Phase 5** - Begin Capstone Project

---

**Good luck with Phase 4! Remember to update your progress in TRACKING.md weekly.**
