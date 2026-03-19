# Recommendation Systems - Case Studies

> Real-world recommendation systems from top companies

---

## Quick Reference

| Company | System | Scale | Key Result |
|---------|--------|-------|------------|
| Netflix | Content recommendations | 230M users | 80% content watched from recs |
| Spotify | Music recommendations | 500M users | 30B playlists created |
| Pinterest | Pin recommendations | 450M users | 2B+ pins saved weekly |
| Instagram | Feed ranking | 2B users | 50% more time spent |
| YouTube | Video recommendations | 2B users | 70% watch time from recs |

---

## Netflix - Recommendation System at Scale

### Company Context
- **Industry:** Streaming Media
- **Users:** 230+ million subscribers
- **Content:** 15,000+ titles
- **Scale:** Petabytes of data processed daily

### The Problem
Netflix needed to:
- Personalize content for 230M+ users with diverse tastes
- Process viewing history in real-time
- Handle cold-start for new users and content
- Support recommendations across multiple devices
- Balance personalization with content discovery

### The Solution

**Architecture - Multi-Stage Pipeline:**

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│    OFFLINE      │     │    NEARLINE     │     │    ONLINE       │
│   Processing    │     │   Processing    │     │   Processing    │
├─────────────────┤     ├─────────────────┤     ├─────────────────┤
│ • Batch jobs    │     │ • Stream proc.  │     │ • Real-time     │
│ • Model training│     │ • Quick updates │     │ • Context-aware │
│ • Deep learning │     │ • Fresh signals │     │ • Instant resp. │
└─────────────────┘     └─────────────────┘     └─────────────────┘
        │                       │                       │
        └───────────────────────┴───────────────────────┘
                                │
                                ▼
                    ┌─────────────────────┐
                    │   Recommendation    │
                    │      Service        │
                    └─────────────────────┘
```

**Key Components:**

1. **Personalization Algorithms:**
   - Collaborative filtering
   - Content-based filtering
   - Deep learning models
   - Hybrid approaches

2. **Feature Engineering:**
   - Viewing history
   - Time of day
   - Device type
   - Social signals
   - Content metadata

3. **A/B Testing Infrastructure:**
   - Every change is tested
   - Statistical significance required
   - Multiple metrics tracked

**Key Technologies:**
- Spark for batch processing
- Flink for streaming
- Custom ML models
- AWS infrastructure

### Trade-offs Made

| Decision | Choice | Trade-off |
|----------|--------|-----------|
| Latency vs Accuracy | Accepted higher latency for better models | Slower response but better recs |
| Cold Start | Hybrid approach with content-based fallback | Some users get generic recs initially |
| Diversity vs Relevance | Balanced both | Sometimes shows less relevant but diverse content |

### The Results

| Metric | Value |
|--------|-------|
| Content watched from recommendations | 80% |
| Annual value from retention | $1B+ |
| A/B tests run per year | 250+ |
| Improvement in content discovery | 5x |

### Key Takeaways

1. **Multi-stage pipelines** enable personalization at scale
2. **A/B testing is essential** - measure everything
3. **Diversity matters** - not just accuracy
4. **Real-time + batch** combination is powerful
5. **Cold start solutions** require hybrid approaches

### Further Reading
- [Netflix Tech Blog - Recommendations](https://netflixtechblog.com/netflix-recommendations-beyond-the-5-stars-part-1-558849f8e48e)
- [Netflix Personalization](https://research.netflix.com/research-area/machine-learning)

### Interview Relevance
Excellent for:
- "Design a recommendation system"
- "How would you handle cold start?"
- "How to scale ML inference?"

---

## Spotify - Discover Weekly & Personalized Playlists

### Company Context
- **Industry:** Music Streaming
- **Users:** 500+ million users
- **Content:** 100+ million tracks
- **Scale:** 30+ billion playlists created

### The Problem
Spotify needed to:
- Help users discover new music they'd love
- Create personalized playlists automatically
- Handle diverse musical tastes
- Update recommendations as tastes change
- Scale to millions of users

### The Solution

**Architecture - Three-Pillar Approach:**

1. **Collaborative Filtering:**
   - User-user similarity
   - Item-item similarity
   - Matrix factorization

2. **Natural Language Processing:**
   - Analyze lyrics
   - Analyze artist bios
   - Analyze blog posts about music
   - Track metadata analysis

3. **Audio Analysis:**
   - Raw audio processing
   - Tempo, key, danceability
   - Neural networks on spectrograms
   - Feature extraction

**Discover Weekly Pipeline:**

```
User Listening History
        │
        ▼
┌─────────────────┐
│ Collaborative   │──▶ Find similar users
│ Filtering       │
└─────────────────┘
        │
        ▼
┌─────────────────┐
│ NLP Analysis    │──▶ Understand context
│ of Music Data   │
└─────────────────┘
        │
        ▼
┌─────────────────┐
│ Audio Analysis  │──▶ Find similar songs
│ Pipeline        │
└─────────────────┘
        │
        ▼
┌─────────────────┐
│   Ranking &     │──▶ Personalize list
│   Filtering     │
└─────────────────┘
        │
        ▼
    Discover Weekly
    (30 new songs every Monday)
```

### The Results

| Metric | Value |
|--------|-------|
| Users engaged with Discover Weekly | 40M+ |
| Playlists created | 30B+ |
| User retention increase | +25% |
| New artists discovered | Millions |

### Key Takeaways

1. **Multiple signals** improve recommendations
2. **Audio analysis** provides unique insights
3. **Consistency builds trust** - same time every week
4. **Serendipity matters** - surprise users with new discoveries
5. **User feedback loops** improve quality over time

### Further Reading
- [Spotify Engineering Blog](https://engineering.atspotify.com/)
- [How Spotify Works](https://medium.com/s/story/spotifys-discover-weekly-how-machine-learning-finds-your-new-music-19dcf23b6c47)

---

## Pinterest - Visual Recommendations with PinSage

### Company Context
- **Industry:** Visual Discovery
- **Users:** 450+ million users
- **Content:** 200+ billion pins
- **Scale:** 2B+ pins saved weekly

### The Problem
Pinterest needed to:
- Recommend visually similar pins
- Handle graph-based relationships
- Process billions of images
- Scale to hundreds of millions of users
- Provide real-time recommendations

### The Solution

**PinSage - Graph Neural Network:**

```
┌─────────────────────────────────────────────────────┐
│                    PIN GRAPH                         │
│                                                      │
│   Pin ─── Board ─── Pin ─── Board ─── Pin           │
│    │                   │                   │         │
│   User ───────────── User ────────────── User       │
│                                                      │
└─────────────────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────┐
│              GRAPH NEURAL NETWORK                    │
│                                                      │
│   1. Sample neighborhood around target pin          │
│   2. Aggregate features from neighbors              │
│   3. Combine with pin's own features                │
│   4. Output embedding for recommendation            │
│                                                      │
└─────────────────────────────────────────────────────┘
```

**Key Innovations:**
- Random walk sampling for neighborhoods
- Efficient graph convolution
- Multi-GPU training
- Production-ready at scale

### The Results

| Metric | Value |
|--------|-------|
| Engagement increase | +40% |
| Pins saved increase | +25% |
| Model training time | 2 hours (vs days) |
| Scale | 3B pins processed |

### Key Takeaways

1. **Graph structure** adds valuable context
2. **Visual + graph features** combined is powerful
3. **Efficient sampling** enables scale
4. **Graph neural networks** work in production

### Further Reading
- [PinSage Paper](https://arxiv.org/abs/1806.01973)
- [Pinterest Engineering Blog](https://medium.com/pinterest-engineering)

---

## Instagram - Feed Ranking Algorithm

### Company Context
- **Industry:** Social Media
- **Users:** 2+ billion users
- **Content:** 100+ million photos/videos daily
- **Scale:** Billions of interactions per day

### The Problem
Instagram needed to:
- Show most relevant content first
- Handle real-time content creation
- Personalize for 2B users
- Balance different content types
- Keep users engaged

### The Solution

**Multi-Objective Ranking:**

```
Content Candidates (all followees + suggested)
        │
        ▼
┌─────────────────────────────────────────┐
│         FEATURE EXTRACTION               │
│  • User-post interaction history         │
│  • Post features (type, recency)         │
│  • User features (activity, interests)   │
│  • Context features (time, device)       │
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│         RANKING MODEL                    │
│  • Multi-layer perceptron                │
│  • Predict multiple objectives           │
│  • Combine into final score              │
└─────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────┐
│         FINAL FEED                       │
│  • Ranked by predicted engagement        │
│  • Diversified for variety               │
│  • Updated in real-time                  │
└─────────────────────────────────────────┘
```

**Predicted Outcomes:**
- Likelihood to like
- Likelihood to comment
- Likelihood to share
- Likelihood to save
- Time spent viewing

### The Results

| Metric | Value |
|--------|-------|
| Time spent on app | +50% |
| Engagement rate | +30% |
| Content diversity | Improved |
| User satisfaction | Increased |

### Key Takeaways

1. **Multi-objective optimization** balances different goals
2. **Real-time updates** keep feed fresh
3. **Diversity** prevents echo chambers
4. **User feedback loops** improve ranking

### Further Reading
- [Instagram Engineering Blog](https://engineering.fb.com/category/internals/instagram/)

---

## YouTube - Video Recommendations

### Company Context
- **Industry:** Video Streaming
- **Users:** 2+ billion users
- **Content:** 800+ million videos
- **Scale:** 1B+ hours watched daily

### The Problem
YouTube needed to:
- Recommend from massive content catalog
- Handle cold start for new videos
- Scale to billions of users
- Provide real-time recommendations
- Balance relevance with discovery

### The Solution

**Two-Stage Architecture:**

```
Stage 1: CANDIDATE GENERATION
┌─────────────────────────────────────────┐
│  • Collaborative filtering              │
│  • Content-based filtering              │
│  • Millions → Hundreds of candidates    │
│  • Fast, scalable                       │
└─────────────────────────────────────────┘
        │
        ▼
Stage 2: RANKING
┌─────────────────────────────────────────┐
│  • Rich features for each candidate     │
│  • Deep neural network                  │
│  • Hundreds → Few dozen recommendations │
│  • Accurate, personalized               │
└─────────────────────────────────────────┘
```

**Key Features:**
- Watch history
- Search history
- Video embeddings
- User demographics
- Time features

### The Results

| Metric | Value |
|--------|-------|
| Watch time from recommendations | 70% |
| Daily active users | 2B+ |
| Videos recommended daily | Billions |

### Key Takeaways

1. **Two-stage approach** balances scale and accuracy
2. **Deep learning** improves ranking quality
3. **Freshness** matters for video content
4. **User signals** are most predictive

### Further Reading
- [YouTube Recommendations Paper](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/45530.pdf)
- [Deep Neural Networks for YouTube](https://research.google.com/pubs/pub45918.html)

---

## Quick Comparison

| Aspect | Netflix | Spotify | Pinterest | Instagram | YouTube |
|--------|---------|---------|-----------|-----------|---------|
| Primary Method | Collaborative + Deep Learning | Collaborative + Audio + NLP | Graph Neural Networks | Multi-objective Ranking | Two-Stage Deep Learning |
| Scale | 230M users | 500M users | 450M users | 2B users | 2B users |
| Content Type | Video | Music | Images | Photos/Video | Video |
| Key Innovation | Multi-stage pipeline | Audio analysis | Graph-based | Multi-objective | Two-stage |
| Cold Start Solution | Hybrid approach | Content-based | Visual features | Content-based | Content embeddings |

---

## Interview Practice Questions

1. How would you design a recommendation system for a new streaming platform?
2. How do you handle cold start for new users?
3. How do you balance personalization with content discovery?
4. How would you measure recommendation quality?
5. How do you handle scale with millions of users and items?

---

**Next:** [Fraud Detection Case Studies](fraud_detection.md)
