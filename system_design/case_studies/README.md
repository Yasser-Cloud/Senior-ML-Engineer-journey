# ML System Design Case Studies

> Learn from real-world ML systems at top companies

---

## Why Study Case Studies?

| Benefit | Description |
|---------|-------------|
| **Context** | See WHY concepts matter in production |
| **Proof** | See WHAT value companies gained |
| **Trade-offs** | Understand real architectural decisions |
| **Interview Ready** | Have SPECIFIC examples to cite |
| **Motivation** | See real business impact |

---

## How to Study a Case Study

### The 5-Step Method

```
1. UNDERSTAND the problem and constraints
   ↓
2. ANALYZE the architecture and design decisions
   ↓
3. QUESTION why they made these choices
   ↓
4. COMPARE with alternatives and your own ideas
   ↓
5. APPLY learnings to your own projects
```

### Questions to Ask

When reading any case study, ask yourself:

1. **Problem:** What business problem were they solving?
2. **Constraints:** What limitations did they have (scale, latency, cost)?
3. **Alternatives:** What other approaches could they have taken?
4. **Trade-offs:** What did they give up by choosing this approach?
5. **Results:** How did they measure success?

---

## Case Study Categories

### By ML Use Case

| Category | File | Companies Covered |
|----------|------|-------------------|
| Recommendations | [recommendations.md](recommendations.md) | Netflix, Spotify, Pinterest, Instagram, YouTube |
| Fraud Detection | [fraud_detection.md](fraud_detection.md) | Stripe, Uber, Grab, PayPal, BlaBlaCar |
| Search & Ranking | [search_ranking.md](search_ranking.md) | LinkedIn, Etsy, Instacart, Algolia, Pinterest |
| LLM Applications | [llm_applications.md](llm_applications.md) | GitHub, Meta, Salesforce, Notion, OpenAI |
| Forecasting | [forecasting.md](forecasting.md) | Uber, DoorDash, Airbnb, Lyft |
| Personalization | [personalization.md](personalization.md) | TikTok, YouTube, Airbnb, Netflix |

### By Phase

| Phase | Recommended Case Studies |
|-------|-------------------------|
| Phase 1: Production ML | Netflix ML Pipeline, Spotify Experiments, Uber Model Serving |
| Phase 2: Data Engineering | Airbnb Data Platform, Uber Streaming, Netflix Spark Jobs |
| Phase 3: Production LLMs | GitHub Copilot, Meta Code Llama, Salesforce AI |
| Phase 4: System Design | Instagram Scaling, Twitter Caching, Pinterest Recommendations |

---

## Learning Path

### Beginner Path
1. Start with **recommendations.md** - Most common ML system
2. Then **search_ranking.md** - Complements recommendations
3. Move to **personalization.md** - Combines both concepts

### Intermediate Path
1. Study **fraud_detection.md** - Different ML patterns
2. Then **forecasting.md** - Time series concepts
3. Understand trade-offs in each approach

### Advanced Path
1. Deep dive into **llm_applications.md** - Cutting-edge systems
2. Compare approaches across all categories
3. Apply patterns to your capstone project

---

## How to Use in Interviews

### The "I've Seen This Before" Approach

Instead of giving generic answers, cite specific examples:

**Before:**
> "I would use collaborative filtering for recommendations."

**After:**
> "I'd approach this similar to Netflix's architecture, which combines collaborative filtering with content-based methods. They achieved 80% of content watched from recommendations by using a multi-stage pipeline with offline, nearline, and online processing. Key considerations include..."

### Case Study Cheat Sheet

| Interview Question | Case Study to Cite |
|--------------------|-------------------|
| Design a recommendation system | Netflix, Spotify |
| Design a fraud detection system | Stripe, Uber |
| Design a search system | LinkedIn, Etsy |
| Design an LLM application | GitHub Copilot, Notion AI |
| Scale a system to millions of users | Instagram, TikTok |
| Handle real-time ML | Uber, DoorDash |

---

## Case Study Sources

### Primary Repositories
| Repository | Focus | Link |
|------------|-------|------|
| ML System Design Case Studies | 300+ ML case studies | [GitHub](https://github.com/Engineer1999/A-Curated-List-of-ML-System-Design-Case-Studies) |
| System Design Academy | General + AI | [GitHub](https://github.com/systemdesign42/system-design-academy) |

### Company Tech Blogs
| Company | Blog URL |
|---------|----------|
| Netflix | https://netflixtechblog.com/ |
| Uber | https://www.uber.com/blog/engineering/ |
| Airbnb | https://medium.com/airbnb-engineering |
| Spotify | https://engineering.atspotify.com/ |
| Stripe | https://stripe.com/blog/engineering |
| Meta | https://engineering.fb.com/ |
| Pinterest | https://medium.com/pinterest-engineering |

---

## Tips for Maximum Learning

1. **Read actively** - Take notes, draw diagrams
2. **Question everything** - Why this choice? What alternatives?
3. **Build mental models** - Create patterns you can apply
4. **Connect concepts** - How does this relate to what you've learned?
5. **Practice explaining** - Can you explain it to someone else?

---

## Quick Reference: Key Metrics

| Company | System | Key Metric | Value |
|---------|--------|------------|-------|
| Netflix | Recommendations | Content watched from recs | 80% |
| Spotify | Discover Weekly | User engagement | +25% |
| Stripe | Fraud detection | False positive rate | <0.1% |
| Uber | ETA prediction | Accuracy | 97% |
| DoorDash | Demand forecasting | Prediction accuracy | 90%+ |
| GitHub | Copilot | Code acceptance | 40% |

---

**Start exploring the case studies in each category to see how top companies build ML systems!**
