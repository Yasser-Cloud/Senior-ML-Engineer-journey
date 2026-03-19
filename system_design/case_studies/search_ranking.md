# Search & Ranking - Case Studies

> Real-world search and ranking systems from top companies

---

## Quick Reference

| Company | System | Scale | Key Result |
|---------|--------|-------|------------|
| LinkedIn | Talent search | 900M members | 50% relevance improvement |
| Etsy | Product search | 95M products | 20% conversion increase |
| Instacart | Product search | 500M+ products | 10% add-to-cart increase |
| Algolia | Search as a service | 10B+ queries/year | Sub-50ms latency |
| Pinterest | Visual search | 200B pins | 60% engagement increase |

---

## LinkedIn - Talent Search & Ranking

### Company Context
- **Industry:** Professional Network
- **Users:** 900+ million members
- **Content:** Profiles, jobs, posts
- **Scale:** Billions of searches monthly

### The Problem
LinkedIn needed to:
- Match candidates to job postings
- Help recruiters find candidates
- Handle complex query intent
- Rank millions of profiles
- Provide real-time results

### The Solution

**Learning-to-Rank Architecture:**

```
Query + Context
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           CANDIDATE GENERATION                       │
│  • Boolean matching                                  │
│  • Index lookup                                      │
│  • Millions → Thousands of candidates               │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           RANKING MODEL                              │
│  • Gradient Boosted Trees                            │
│  • Multi-objective optimization                      │
│  • Thousands → Ranked results                        │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           RE-RANKING                                 │
│  • Diversity                                         │
│  • Freshness                                         │
│  • Personalization                                   │
└─────────────────────────────────────────────────────┘
```

**Key Features:**
- Query features (keywords, filters)
- Candidate features (skills, experience)
- Interaction features (past behavior)
- Context features (location, industry)

### The Results

| Metric | Value |
|--------|-------|
| Relevance improvement | 50% |
| Recruiter efficiency | +30% |
| Search latency | < 100ms |
| Queries processed | Billions/month |

### Key Takeaways

1. **Learning-to-rank** significantly improves relevance
2. **Multi-objective** optimization balances goals
3. **Diversity** prevents monotonous results
4. **Real-time features** capture intent

### Further Reading
- [LinkedIn Engineering Blog](https://engineering.linkedin.com/blog)

---

## Etsy - Semantic Product Search

### Company Context
- **Industry:** E-commerce
- **Users:** 95+ million products
- **Sellers:** 7.5+ million sellers
- **Scale:** 100M+ searches daily

### The Problem
Etsy needed to:
- Match queries to unique products
- Handle diverse product vocabulary
- Support visual search
- Scale to millions of products
- Improve conversion rate

### The Solution

**Semantic Search with Embeddings:**

```
User Query: "vintage leather bag"
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           QUERY UNDERSTANDING                        │
│  • Text embedding (BERT-based)                       │
│  • Intent classification                             │
│  • Entity extraction                                 │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           RETRIEVAL                                  │
│  • Vector similarity search                          │
│  • Approximate nearest neighbor                      │
│  • Millions → Thousands                              │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           RANKING                                    │
│  • Learning-to-rank model                            │
│  • Business rules                                    │
│  • Personalization                                   │
└─────────────────────────────────────────────────────┘
```

**Key Innovations:**
- Product embeddings from text + images
- Multi-modal search (text + visual)
- Real-time personalization
- A/B testing infrastructure

### The Results

| Metric | Value |
|--------|-------|
| Conversion rate | +20% |
| Search relevance | +35% |
| Add-to-cart rate | +10% |
| Latency | < 200ms |

### Key Takeaways

1. **Semantic embeddings** handle vocabulary mismatch
2. **Multi-modal search** improves recall
3. **Vector search** scales to millions
4. **Personalization** increases conversion

### Further Reading
- [Etsy Engineering Blog](https://www.etsy.com/engineering)

---

## Instacart - Real-Time Product Search

### Company Context
- **Industry:** Grocery Delivery
- **Users:** Millions of customers
- **Products:** 500M+ products across stores
- **Scale:** Real-time inventory updates

### The Problem
Instacart needed to:
- Search across multiple stores
- Handle real-time inventory
- Support substitution suggestions
- Scale to millions of products
- Optimize for add-to-cart

### The Solution

**Multi-Store Search Architecture:**

```
Query + Location
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           QUERY PROCESSING                           │
│  • Spell correction                                  │
│  • Synonym expansion                                 │
│  • Category prediction                               │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           STORE SELECTION                            │
│  • Find nearby stores                                │
│  • Check inventory                                   │
│  • Filter by availability                            │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           RANKING                                    │
│  • Relevance score                                   │
│  • Popularity score                                  │
│  • Availability score                                │
│  • Price score                                       │
└─────────────────────────────────────────────────────┘
```

**Key Features:**
- Product features (name, category, price)
- Store features (location, inventory)
- User features (history, preferences)
- Query features (intent, modifiers)

### The Results

| Metric | Value |
|--------|-------|
| Add-to-cart rate | +10% |
| Search satisfaction | +25% |
| Query latency | < 150ms |
| Substitution acceptance | +15% |

### Key Takeaways

1. **Real-time inventory** is critical for grocery
2. **Multi-store search** adds complexity
3. **Substitution** improves user experience
4. **Local relevance** matters more than global

### Further Reading
- [Instacart Engineering Blog](https://tech.instacart.com/)

---

## Pinterest - Visual Search with Lens

### Company Context
- **Industry:** Visual Discovery
- **Users:** 450+ million users
- **Content:** 200+ billion pins
- **Scale:** Visual search across billions of images

### The Problem
Pinterest needed to:
- Enable search by image
- Find visually similar pins
- Handle diverse image types
- Scale to billions of images
- Provide instant results

### The Solution

**Visual Search Pipeline:**

```
Image Input (camera or upload)
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           FEATURE EXTRACTION                         │
│  • Deep CNN for visual features                      │
│  • Object detection                                  │
│  • Embedding generation                              │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           VISUAL RETRIEVAL                           │
│  • Vector similarity search                          │
│  • Approximate nearest neighbor                      │
│  • Billions → Hundreds                               │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           RANKING                                    │
│  • Visual similarity                                 │
│  • Popularity                                        │
│  • Personalization                                   │
└─────────────────────────────────────────────────────┘
```

**Key Technologies:**
- Deep CNNs for embeddings
- FAISS for vector search
- Object detection models
- Real-time inference

### The Results

| Metric | Value |
|--------|-------|
| Engagement increase | +60% |
| Visual search queries | Millions/day |
| Retrieval latency | < 200ms |
| User satisfaction | +40% |

### Key Takeaways

1. **Visual embeddings** enable image search
2. **Vector search** scales to billions
3. **Object detection** adds precision
4. **Combined with text** improves results

### Further Reading
- [Pinterest Engineering Blog](https://medium.com/pinterest-engineering)

---

## Key Patterns for Search & Ranking

### Two-Stage Architecture

```
Stage 1: RETRIEVAL (Fast, Recall-focused)
- Inverted index
- Vector search
- Simple ranking
- Millions → Thousands

Stage 2: RANKING (Accurate, Precision-focused)
- ML models
- Rich features
- Personalization
- Thousands → Ranked list
```

### Key Features

| Category | Examples |
|----------|----------|
| Query | Text, intent, entities |
| Document | Content, popularity, freshness |
| User | History, preferences, context |
| Interaction | Clicks, purchases, dwell time |

### Evaluation Metrics

| Metric | Description |
|--------|-------------|
| NDCG | Ranking quality |
| MRR | First relevant result position |
| Recall | Relevant results found |
| Latency | Response time |
| CTR | Click-through rate |

---

## Interview Practice Questions

1. How would you design a search system for an e-commerce platform?
2. How do you handle query understanding and intent?
3. What is learning-to-rank and when would you use it?
4. How do you implement semantic search?
5. How would you personalize search results?

---

**Next:** [LLM Applications Case Studies](llm_applications.md)
