# Fraud Detection - Case Studies

> Real-world fraud detection systems from top companies

---

## Quick Reference

| Company | System | Scale | Key Result |
|---------|--------|-------|------------|
| Stripe | Payment fraud | $1T+ processed | 99.9% fraud blocked |
| Uber | Account fraud | 131M users | 80% fraud reduction |
| Grab | Payment fraud | 180M users | 95% fraud detected |
| PayPal | Transaction fraud | 400M users | $1.5B fraud prevented |
| BlaBlaCar | Identity fraud | 100M users | 90% fraud blocked |

---

## Stripe - Real-Time Fraud Detection

### Company Context
- **Industry:** Payments
- **Users:** Millions of businesses
- **Transactions:** $1T+ processed annually
- **Scale:** 100+ countries, 135+ currencies

### The Problem
Stripe needed to:
- Detect fraud in real-time (< 100ms)
- Handle diverse payment patterns
- Reduce false positives (legitimate transactions blocked)
- Adapt to new fraud patterns
- Scale to millions of transactions daily

### The Solution

**Architecture - Multi-Layer Detection:**

```
Transaction Request
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           REAL-TIME SCORING (< 100ms)               │
├─────────────────────────────────────────────────────┤
│  • Feature extraction                                │
│  • ML model inference                                │
│  • Risk scoring                                      │
│  • Decision (approve/deny/review)                   │
└─────────────────────────────────────────────────────┘
        │
        ├──── Low Risk ────▶ Approve
        │
        ├──── Medium Risk ──▶ Additional checks
        │
        └──── High Risk ────▶ Deny / Manual review
```

**Key Components:**

1. **Feature Engineering:**
   - Transaction features (amount, currency, time)
   - User features (history, behavior patterns)
   - Device features (fingerprint, IP, location)
   - Velocity features (transaction frequency)
   - Network features (connections to other users)

2. **ML Models:**
   - Gradient Boosted Trees for speed
   - Neural networks for complex patterns
   - Ensemble approach
   - Real-time inference

3. **Graph Features:**
   - User connections
   - Device sharing
   - Payment patterns
   - Network analysis

**Key Technologies:**
- Real-time feature store
- Model serving infrastructure
- Graph database for network analysis
- Stream processing for velocity features

### The Results

| Metric | Value |
|--------|-------|
| Fraud prevented | $1.5B+ annually |
| False positive rate | < 0.1% |
| Detection latency | < 50ms |
| Fraud blocked | 99.9% |

### Key Takeaways

1. **Real-time features** are critical for fraud detection
2. **Graph features** catch sophisticated fraud rings
3. **Low false positives** are as important as detection
4. **Continuous adaptation** needed as fraud evolves
5. **Multi-layer approach** provides defense in depth

### Further Reading
- [Stripe Blog - Machine Learning for Fraud](https://stripe.com/blog/machine-learning-for-fraud-prevention)
- [Stripe Radar](https://stripe.com/radar)

---

## Uber - Account Fraud Detection

### Company Context
- **Industry:** Ride-sharing
- **Users:** 131+ million users
- **Transactions:** Billions of rides
- **Scale:** 10,000+ cities

### The Problem
Uber needed to:
- Detect fake accounts and bots
- Prevent account takeovers
- Handle diverse fraud types
- Scale to millions of daily signups
- Balance security with user experience

### The Solution

**Multi-Model Approach:**

```
User Action (signup, login, transaction)
        │
        ▼
┌─────────────────────────────────────────────────────┐
│              FEATURE COLLECTION                      │
│  • Device fingerprint                                │
│  • Behavioral patterns                               │
│  • Location data                                     │
│  • Network features                                  │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│              ENSEMBLE MODELS                         │
│  • Anomaly detection                                 │
│  • Classification models                             │
│  • Graph neural networks                             │
│  • Rule-based systems                                │
└─────────────────────────────────────────────────────┘
        │
        ▼
    Risk Score + Action
```

**Fraud Types Detected:**
- Fake account creation
- Account takeovers
- Payment fraud
- Promotion abuse
- Driver fraud

### The Results

| Metric | Value |
|--------|-------|
| Fraud reduction | 80% |
| Fake accounts blocked | Millions |
| Account takeovers prevented | 90%+ |
| Detection speed | Real-time |

### Key Takeaways

1. **Device fingerprinting** catches repeat offenders
2. **Behavioral analysis** identifies bots
3. **Ensemble models** improve accuracy
4. **Real-time detection** prevents fraud before impact

### Further Reading
- [Uber Engineering Blog - Fraud Detection](https://www.uber.com/blog/engineering/)

---

## Grab - Real-Time Fraud Detection at Scale

### Company Context
- **Industry:** Super-app (rides, food, payments)
- **Users:** 180+ million users
- **Transactions:** Billions annually
- **Scale:** Southeast Asia's largest super-app

### The Problem
Grab needed to:
- Detect fraud across multiple services
- Handle diverse fraud patterns
- Scale to millions of daily transactions
- Maintain low latency (< 100ms)
- Adapt to regional fraud differences

### The Solution

**Real-Time ML Pipeline:**

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  FEATURE        │     │  MODEL          │     │  DECISION       │
│  EXTRACTION     │────▶│  SERVING        │────▶│  ENGINE         │
│  (Real-time)    │     │  (Ensemble)     │     │  (Rules + ML)   │
└─────────────────┘     └─────────────────┘     └─────────────────┘
        │                       │                       │
        │                       │                       │
        ▼                       ▼                       ▼
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  Kafka          │     │  Feature Store  │     │  Monitoring     │
│  (Streaming)    │     │  (Redis)        │     │  (Dashboards)   │
└─────────────────┘     └─────────────────┘     └─────────────────┘
```

**Key Components:**
- Real-time feature computation
- Velocity features (transaction frequency)
- Cross-service fraud detection
- Automated model retraining

### The Results

| Metric | Value |
|--------|-------|
| Fraud detection rate | 95%+ |
| False positive rate | < 1% |
| Detection latency | < 100ms |
| Fraud prevented | $100M+ annually |

### Key Takeaways

1. **Real-time features** essential for instant decisions
2. **Cross-service patterns** catch sophisticated fraud
3. **Automated retraining** adapts to new patterns
4. **Feature store** enables consistent serving

### Further Reading
- [Grab Tech Blog](https://engineering.grab.com/)

---

## PayPal - Transaction Fraud at Scale

### Company Context
- **Industry:** Digital Payments
- **Users:** 400+ million users
- **Transactions:** Billions annually
- **Scale:** 200+ markets

### The Problem
PayPal needed to:
- Process billions of transactions
- Detect fraud in milliseconds
- Handle global payment patterns
- Reduce false positives
- Comply with regulations globally

### The Solution

**Deep Learning Fraud Detection:**

```
Transaction Features
        │
        ▼
┌─────────────────────────────────────────────────────┐
│              DEEP LEARNING MODEL                     │
│                                                      │
│   Input Layer: Features (transaction, user, device) │
│        ↓                                            │
│   Hidden Layers: Dense + Attention                  │
│        ↓                                            │
│   Output Layer: Fraud probability                   │
│                                                      │
└─────────────────────────────────────────────────────┘
        │
        ▼
    Risk Score (0-1)
```

**Key Innovations:**
- Deep learning for complex patterns
- Attention mechanisms for important features
- Transfer learning across markets
- Real-time model updates

### The Results

| Metric | Value |
|--------|-------|
| Fraud prevented | $1.5B+ annually |
| Detection rate | 99%+ |
| False positive rate | 0.1% |
| Model update frequency | Daily |

### Key Takeaways

1. **Deep learning** captures complex fraud patterns
2. **Transfer learning** helps new markets
3. **Continuous updates** stay ahead of fraudsters
4. **Global scale** requires diverse models

### Further Reading
- [PayPal Tech Blog](https://www.paypal.com/us/brc/topics/technology)

---

## Comparison Table

| Aspect | Stripe | Uber | Grab | PayPal |
|--------|--------|------|------|--------|
| Primary Model | GBT + Neural Nets | Ensemble | Real-time ML | Deep Learning |
| Latency Target | < 100ms | Real-time | < 100ms | Milliseconds |
| Key Feature | Graph features | Device fingerprint | Velocity | Deep patterns |
| Scale | $1T+ | 131M users | 180M users | 400M users |
| Fraud Type | Payment | Account | Multi-service | Transaction |

---

## Key Patterns for Fraud Detection

### 1. Feature Engineering

| Category | Examples |
|----------|----------|
| Transaction | Amount, currency, time, merchant |
| User | History, behavior, patterns |
| Device | Fingerprint, IP, location |
| Velocity | Transaction frequency, patterns |
| Network | Connections, shared devices |

### 2. Model Architecture

```
Typical Fraud Detection Stack:

┌─────────────────┐
│ Rule Engine     │ ← Fast, explainable
└────────┬────────┘
         │
┌────────▼────────┐
│ ML Classification│ ← Accurate, adaptive
│ (GBT, Neural)   │
└────────┬────────┘
         │
┌────────▼────────┐
│ Anomaly Detection│ ← Catch unknown patterns
└─────────────────┘
```

### 3. Evaluation Metrics

| Metric | Why Important |
|--------|---------------|
| Precision | Avoid blocking legitimate users |
| Recall | Catch as much fraud as possible |
| F1 Score | Balance precision and recall |
| Latency | Real-time decision required |
| False Positive Rate | User experience impact |

---

## Interview Practice Questions

1. How would you design a fraud detection system for a payment platform?
2. How do you balance fraud detection with false positives?
3. What features would you use for detecting fake accounts?
4. How do you handle concept drift in fraud detection?
5. How would you detect fraud rings using graph features?

---

**Next:** [Search & Ranking Case Studies](search_ranking.md)
