# Personalization - Case Studies

> Real-world personalization systems from top companies

---

## Quick Reference

| Company | System | Scale | Key Result |
|---------|--------|-------|------------|
| TikTok | For You feed | 1B+ users | 95% user retention |
| YouTube | Recommendations | 2B+ users | 70% watch time from recs |
| Netflix | Personalization | 230M users | 80% content from recs |
| Spotify | Discover Weekly | 500M users | 40M+ users engaged |
| Amazon | Product recs | 300M customers | 35% revenue from recs |

---

## TikTok - For You Page Algorithm

### Company Context
- **Industry:** Social Media
- **Users:** 1+ billion users
- **Content:** Billions of videos
- **Scale:** Highest engagement in social media

### The Problem
TikTok needed to:
- Personalize for diverse global users
- Handle real-time content creation
- Keep users engaged for hours
- Support new creators discovery
- Scale to billions of daily views

### The Solution

**Real-Time Personalization Engine:**

```
User Opens App
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           USER STATE                                │
│  • Watch history                                     │
│  • Interaction signals (like, share, comment)        │
│  • Session context                                   │
│  • Real-time behavior                                │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           CANDIDATE GENERATION                       │
│  • Content pool                                      │
│  • Creator diversity                                 │
│  • Fresh content                                     │
│  • Viral potential                                   │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           RANKING MODEL                              │
│  • Watch time prediction                             │
│  • Engagement prediction                             │
│  • Multi-objective optimization                      │
│  • Real-time scoring                                 │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           RE-RANKING                                 │
│  • Diversity                                         │
│  • Creator fairness                                  │
│  • Content freshness                                 │
│  • Policy compliance                                 │
└─────────────────────────────────────────────────────┘
```

**Key Innovations:**
- Real-time behavior signals
- Watch time as primary metric
- Creator diversity algorithms
- Fresh content prioritization

### The Results

| Metric | Value |
|--------|-------|
| User retention | 95%+ |
| Average session time | 95 minutes |
| Daily active users | 1B+ |
| Engagement rate | Highest in industry |

### Key Takeaways

1. **Real-time signals** are crucial
2. **Watch time** predicts engagement
3. **Diversity** prevents monotony
4. **Fresh content** keeps users engaged
5. **Creator fairness** builds ecosystem

### Further Reading
- [How TikTok Recommends Videos](https://newsroom.tiktok.com/en-us/how-tiktok-recommends-videos-for-you)

---

## YouTube - Video Recommendations

### Company Context
- **Industry:** Video Streaming
- **Users:** 2+ billion users
- **Content:** Billions of videos
- **Scale:** 1B+ hours watched daily

### The Problem
YouTube needed to:
- Personalize from massive catalog
- Handle new video cold start
- Balance different content types
- Scale to billions of users
- Keep users watching longer

### The Solution

**Two-Tower Architecture:**

```
┌─────────────────────────────────────────────────────┐
│           CANDIDATE GENERATION                       │
│  • Collaborative filtering                           │
│  • Content-based filtering                           │
│  • Millions → Hundreds                               │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           RANKING                                    │
│  • Deep neural network                               │
│  • Rich features                                     │
│  • Multiple objectives                               │
│  • Hundreds → Dozens                                 │
└─────────────────────────────────────────────────────┘
```

**Key Features:**
- User watch history
- Video embeddings
- Time features
- Context features

### The Results

| Metric | Value |
|--------|-------|
| Watch time from recs | 70% |
| Daily watch hours | 1B+ |
| Videos recommended | Billions |
| User satisfaction | High |

### Key Takeaways

1. **Two-stage approach** enables scale
2. **Deep learning** improves ranking
3. **Freshness** matters for video
4. **Multi-objective** balances goals

### Further Reading
- [YouTube Recommendations Paper](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/45530.pdf)

---

## Netflix - Personalization at Scale

### Company Context
- **Industry:** Streaming
- **Users:** 230+ million users
- **Content:** 15,000+ titles
- **Scale:** Personalization leader

### The Problem
Netflix needed to:
- Personalize for diverse tastes
- Handle multiple profiles per account
- Optimize thumbnail selection
- Support different devices
- A/B test everything

### The Solution

**Multi-Faceted Personalization:**

```
┌─────────────────────────────────────────────────────┐
│           PERSONALIZATION LAYERS                     │
├─────────────────────────────────────────────────────┤
│                                                      │
│  1. Row Selection        → Which categories?        │
│  2. Row Ranking          → Order of categories      │
│  3. Title Selection      → Which titles in row?     │
│  4. Title Ranking        → Order of titles          │
│  5. Artwork Selection    → Personalized thumbnails  │
│                                                      │
└─────────────────────────────────────────────────────┘
```

**Key Innovations:**
- Personalized thumbnails
- Multiple personalization layers
- Extensive A/B testing
- Multi-armed bandits

### The Results

| Metric | Value |
|--------|-------|
| Content watched from recs | 80% |
| A/B tests per year | 250+ |
| Value from personalization | $1B+ |
| Thumbnail improvement | +20% CTR |

### Key Takeaways

1. **Layered personalization** handles complexity
2. **Personalized artwork** increases engagement
3. **A/B testing** validates decisions
4. **Bandit algorithms** optimize in real-time

### Further Reading
- [Netflix Tech Blog](https://netflixtechblog.com/)

---

## Amazon - Product Recommendations

### Company Context
- **Industry:** E-commerce
- **Users:** 300+ million customers
- **Products:** Billions of products
- **Scale:** E-commerce leader

### The Problem
Amazon needed to:
- Recommend from massive catalog
- Handle purchase intent
- Scale to billions of products
- Personalize in real-time
- Optimize for conversion

### The Solution

**Item-to-Item Collaborative Filtering:**

```
User Views Product A
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           SIMILAR ITEMS                              │
│  • "Customers who bought A also bought..."           │
│  • Collaborative filtering                           │
│  • Real-time computation                             │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           PERSONALIZED RANKING                       │
│  • User purchase history                             │
│  • Browsing behavior                                 │
│  • Context signals                                   │
└─────────────────────────────────────────────────────┘
```

**Key Features:**
- Purchase history
- Browse history
- Cart contents
- Search queries
- Wish lists

### The Results

| Metric | Value |
|--------|-------|
| Revenue from recommendations | 35% |
| Conversion rate lift | +20% |
| Products recommended | Billions |
| Customer satisfaction | High |

### Key Takeaways

1. **Item-to-item CF** scales well
2. **Real-time signals** improve relevance
3. **Multiple touchpoints** for recommendations
4. **Conversion optimization** is key

### Further Reading
- [Amazon Recommendations](https://www.amazon.science/)

---

## Key Patterns for Personalization

### Architecture Pattern

```
┌─────────────────────────────────────────────────────┐
│           PERSONALIZATION STACK                      │
├─────────────────────────────────────────────────────┤
│                                                      │
│  Layer 1: User Understanding                        │
│  • Profile, history, preferences                    │
│                                                      │
│  Layer 2: Candidate Generation                      │
│  • Collaborative filtering, content-based           │
│                                                      │
│  Layer 3: Ranking                                   │
│  • ML models, multi-objective                       │
│                                                      │
│  Layer 4: Re-ranking                                │
│  • Diversity, freshness, business rules             │
│                                                      │
└─────────────────────────────────────────────────────┘
```

### Key Metrics

| Metric | Description |
|--------|-------------|
| CTR | Click-through rate |
| Engagement | Time spent, interactions |
| Conversion | Purchases, sign-ups |
| Retention | Return rate |
| Diversity | Variety in recommendations |

---

## Interview Practice Questions

1. How would you design a personalized feed algorithm?
2. How do you balance personalization with discovery?
3. What signals would you use for user preferences?
4. How do you handle the cold start problem?
5. How would you measure personalization quality?

---

**Back to:** [Case Studies Home](README.md)
