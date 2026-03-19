# System Design Practice

> Practice problems for system design interviews

---

## Practice Framework

For each problem, spend 45 minutes and cover:

1. **Clarify** (5 min) - Ask questions, define scope
2. **Define** (5 min) - Requirements, constraints
3. **Design** (10 min) - High-level architecture
4. **Deep dive** (15 min) - Key components
5. **Wrap up** (10 min) - Bottlenecks, scaling

---

## Practice Problems

### Problem 1: Design a URL Shortener

**Requirements:**
- Shorten URLs
- Redirect short URLs to original
- Custom short URLs
- Analytics (click counts)
- 100M URLs/month

**Key Considerations:**
- Hash function design
- Collision handling
- Database schema
- Caching strategy

---

### Problem 2: Design a Rate Limiter

**Requirements:**
- Limit requests per user
- Multiple algorithms (token bucket, sliding window)
- Distributed support
- 10M requests/second

**Key Considerations:**
- Storage choice (Redis)
- Algorithm trade-offs
- Distributed coordination
- Accuracy vs performance

---

### Problem 3: Design a Recommendation System

**Requirements:**
- Personalized recommendations
- Real-time updates
- Multiple recommendation types
- 10M DAU, 100M items

**Key Considerations:**
- Collaborative filtering
- Content-based filtering
- Real-time features
- Cold start problem

---

### Problem 4: Design a Real-time Chat System

**Requirements:**
- One-on-one and group chats
- Message delivery guarantees
- Online/offline status
- 1M concurrent users

**Key Considerations:**
- WebSocket connections
- Message storage
- Push notifications
- Message ordering

---

### Problem 5: Design a Search Engine

**Requirements:**
- Web search
- Ranked results
- Autocomplete
- 1B pages indexed

**Key Considerations:**
- Crawling strategy
- Indexing (inverted index)
- Ranking algorithms
- Query processing

---

## ML-Specific Problems

### Problem 6: Design a Fraud Detection System

**Requirements:**
- Real-time fraud detection
- < 100ms latency
- Model retraining
- Explainability

**Key Considerations:**
- Feature engineering
- Model serving
- Real-time inference
- Drift detection

---

### Problem 7: Design an ML Feature Store

**Requirements:**
- Store and serve features
- Real-time and batch
- Feature versioning
- Team collaboration

**Key Considerations:**
- Storage architecture
- Feature freshness
- API design
- Metadata management

---

### Problem 8: Design an LLM-powered Chatbot

**Requirements:**
- Natural conversation
- Knowledge base integration
- Multiple LLM providers
- Cost optimization

**Key Considerations:**
- RAG architecture
- Conversation memory
- Fallback strategies
- Monitoring

---

## Self-Evaluation Checklist

After each practice session:

- [ ] Did I clarify requirements?
- [ ] Did I define constraints?
- [ ] Did I draw a clear diagram?
- [ ] Did I discuss alternatives?
- [ ] Did I address bottlenecks?
- [ ] Did I consider failure modes?
- [ ] Did I explain trade-offs?

---

## Mock Interview Schedule

| Week | Problem | Focus Area |
|------|---------|------------|
| 1 | URL Shortener | Basics |
| 2 | Rate Limiter | Algorithms |
| 3 | Chat System | Real-time |
| 4 | Search Engine | Scale |
| 5 | Recommendation System | ML |
| 6 | Fraud Detection | ML |
| 7 | Feature Store | ML Infra |
| 8 | LLM Chatbot | LLM |

---

## Resources

- [System Design Primer](https://github.com/donnemartin/system-design-primer)
- [ML Systems Design](https://github.com/chiphuyen/machine-learning-systems-design)
- [Design Gurus](https://www.designgurus.io/)

---

**Practice at least 2 problems per week leading up to your interviews!**
