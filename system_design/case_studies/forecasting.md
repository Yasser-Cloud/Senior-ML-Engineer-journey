# Forecasting - Case Studies

> Real-time forecasting and prediction systems from top companies

---

## Quick Reference

| Company | System | Scale | Key Result |
|---------|--------|-------|------------|
| Uber | ETA prediction | 25M+ trips/day | 97% accuracy |
| DoorDash | Demand forecasting | 500M+ orders/year | 90%+ accuracy |
| Airbnb | Pricing predictions | 6M+ listings | 5% revenue increase |
| Lyft | ETA and surge | 50M+ rides/month | Real-time predictions |
| Amazon | Demand forecasting | Billions of products | 25% inventory reduction |

---

## Uber - ETA Prediction System

### Company Context
- **Industry:** Ride-sharing
- **Users:** 131M+ monthly users
- **Trips:** 25M+ trips per day
- **Scale:** 10,000+ cities

### The Problem
Uber needed to:
- Predict accurate ETAs
- Handle real-time traffic
- Scale to millions of requests
- Account for driver behavior
- Update predictions dynamically

### The Solution

**Real-Time ETA Prediction Pipeline:**

```
Trip Request
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           DATA COLLECTION                            │
│  • Route information                                 │
│  • Traffic data (real-time)                          │
│  • Historical trip data                              │
│  • Weather conditions                                │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           FEATURE ENGINEERING                        │
│  • Route distance                                    │
│  • Traffic density                                   │
│  • Time of day                                       │
│  • Day of week                                       │
│  • Driver patterns                                   │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           ML MODEL                                   │
│  • Gradient Boosted Trees                            │
│  • Deep Learning ensemble                            │
│  • Real-time inference                               │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           POST-PROCESSING                            │
│  • Confidence intervals                              │
│  • Dynamic updates                                   │
│  • User-facing display                               │
└─────────────────────────────────────────────────────┘
```

**Key Components:**
- Real-time traffic ingestion
- Route optimization
- Driver behavior modeling
- Dynamic updates during trip

### The Results

| Metric | Value |
|--------|-------|
| ETA accuracy | 97% |
| Real-time updates | Every 30 seconds |
| Latency | < 100ms |
| User satisfaction | +15% |

### Key Takeaways

1. **Real-time data** is critical for accuracy
2. **Ensemble models** capture complex patterns
3. **Dynamic updates** improve user trust
4. **Confidence intervals** manage expectations

### Further Reading
- [Uber Engineering Blog - ETA](https://www.uber.com/blog/engineering/)

---

## DoorDash - Demand Forecasting

### Company Context
- **Industry:** Food Delivery
- **Users:** 500M+ orders/year
- **Markets:** Thousands of cities
- **Scale:** Real-time demand prediction

### The Problem
DoorDash needed to:
- Predict order demand
- Optimize driver allocation
- Handle peak times
- Account for weather/events
- Scale across markets

### The Solution

**Demand Forecasting Pipeline:**

```
Historical Data + Real-time Signals
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           FEATURE ENGINEERING                        │
│  • Historical orders                                 │
│  • Time features (hour, day, season)                 │
│  • Weather data                                      │
│  • Events and holidays                               │
│  • Market-specific features                          │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           FORECASTING MODEL                          │
│  • Time series models                                │
│  • Machine learning models                           │
│  • Ensemble approach                                 │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           ALLOCATION OPTIMIZATION                    │
│  • Driver positioning                                │
│  • Capacity planning                                 │
│  • Surge pricing                                     │
└─────────────────────────────────────────────────────┘
```

**Key Features:**
- Granular time predictions (15-min intervals)
- Location-level forecasts
- Event detection
- Weather impact modeling

### The Results

| Metric | Value |
|--------|-------|
| Forecast accuracy | 90%+ |
| Driver efficiency | +20% |
| Delivery time reduction | 15% |
| Customer satisfaction | +10% |

### Key Takeaways

1. **Multiple time granularities** for different use cases
2. **External signals** improve accuracy
3. **Ensemble models** handle complexity
4. **Real-time updates** capture changes

### Further Reading
- [DoorDash Engineering Blog](https://doordash.engineering/)

---

## Airbnb - Dynamic Pricing

### Company Context
- **Industry:** Hospitality
- **Listings:** 6M+ active listings
- **Users:** 150M+ users
- **Scale:** 220+ countries

### The Problem
Airbnb needed to:
- Help hosts price optimally
- Handle seasonal variations
- Account for location demand
- Support diverse property types
- Scale to millions of listings

### The Solution

**Pricing Recommendation System:**

```
Listing Data + Market Signals
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           MARKET ANALYSIS                            │
│  • Local demand patterns                             │
│  • Competitor pricing                                │
│  • Seasonal trends                                   │
│  • Events and holidays                               │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           LISTING FEATURES                           │
│  • Property type                                     │
│  • Amenities                                         │
│  • Reviews and ratings                               │
│  • Booking history                                   │
└─────────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────┐
│           PRICE PREDICTION                           │
│  • Machine learning model                            │
│  • Market adjustments                                │
│  • Host customization                                │
└─────────────────────────────────────────────────────┘
```

**Key Innovations:**
- Automated pricing suggestions
- Seasonal adjustments
- Real-time market updates
- Host control options

### The Results

| Metric | Value |
|--------|-------|
| Revenue increase for hosts | +5% |
| Booking rate | +10% |
| Host adoption | High |
| Customer satisfaction | +8% |

### Key Takeaways

1. **Market signals** drive pricing
2. **Property-specific features** matter
3. **Host control** increases adoption
4. **Seasonal patterns** are significant

### Further Reading
- [Airbnb Engineering Blog](https://medium.com/airbnb-engineering)

---

## Key Patterns for Forecasting

### Time Series Architecture

```
┌─────────────────────────────────────────────────────┐
│           FORECASTING STACK                          │
├─────────────────────────────────────────────────────┤
│                                                      │
│  Short-term (hours)     → Real-time models          │
│  Medium-term (days)     → ML models                 │
│  Long-term (months)     → Statistical models        │
│                                                      │
└─────────────────────────────────────────────────────┘
```

### Feature Categories

| Category | Examples |
|----------|----------|
| Time | Hour, day, week, season, holiday |
| Historical | Past values, trends, seasonality |
| External | Weather, events, competitor data |
| Entity | Location, product, user features |

### Model Selection

| Horizon | Recommended Models |
|---------|-------------------|
| Short-term (< 24h) | ARIMA, Prophet, LSTM |
| Medium-term (days-weeks) | XGBoost, LightGBM |
| Long-term (months) | Prophet, Deep Learning |

---

## Interview Practice Questions

1. How would you design a demand forecasting system?
2. How do you handle seasonality in time series?
3. What features would you use for ETA prediction?
4. How do you evaluate forecasting models?
5. How would you handle real-time updates to forecasts?

---

**Next:** [Personalization Case Studies](personalization.md)
