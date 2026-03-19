# Phase 1: Production ML with Made With ML

> Master the complete ML development lifecycle from experimentation to production

**Duration:** 2 months (10 weeks)
**Primary Resource:** [Made With ML](https://madewithml.com/)
**Framework:** PyTorch
**Difficulty:** Intermediate

---

## Learning Objectives

By the end of this phase, you will be able to:

- [ ] Design ML systems with production in mind
- [ ] Build data pipelines for ML
- [ ] Train PyTorch models with proper experiment tracking
- [ ] Create comprehensive test suites
- [ ] Set up CI/CD pipelines for ML
- [ ] Deploy models to production with monitoring

---

## Prerequisites Check

Before starting, ensure you have:

- [ ] Python 3.10+ installed
- [ ] Basic PyTorch knowledge (or willingness to learn)
- [ ] GitHub account
- [ ] VS Code or similar IDE
- [ ] Command line familiarity

---

## Learn from Real Systems

As you progress through this phase, you'll learn patterns used by top companies:

| Company | What You'll Learn | Key Result |
|---------|------------------|------------|
| **Netflix** | ML pipeline design, experiment tracking | 250+ A/B tests/year, $1B+ value |
| **Spotify** | Experiment management at scale | 60% faster iteration time |
| **Uber** | Model serving infrastructure | 50ms latency for millions of requests |
| **Airbnb** | Data quality and feature engineering | 90% reduction in data issues |

**Why This Matters:** These companies have solved the exact problems you'll face. Understanding their approaches will help you make better architectural decisions.

See detailed case studies in:
- [Recommendations Systems](../system_design/case_studies/recommendations.md)
- [Forecasting Systems](../system_design/case_studies/forecasting.md)

---

## Course Structure

Made With ML is organized into 8 sections:

```
1. Design
   - Setup
   - Product Design
   - Systems Design

2. Data
   - Preparation
   - Exploration (EDA)
   - Preprocessing
   - Distributed Data

3. Model
   - Training
   - Experiment Tracking
   - Tuning
   - Evaluation
   - Serving

4. Develop
   - Scripting
   - CLI

5. Utilities
   - Logging
   - Documentation
   - Styling
   - Pre-commit

6. Test
   - Code Tests
   - Data Tests
   - Model Tests

7. Reproducibility
   - Versioning

8. Production
   - Jobs and Services
   - CI/CD
   - Monitoring
   - Data Engineering
```

---

## Weekly Schedule

### Week 1: Setup and Design

**Goals:**
- Set up development environment
- Understand the project structure
- Learn product and systems design

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Watch Setup videos | 1.5h | [Setup](https://madewithml.com/courses/mlops/setup/) |
| Wed | Set up environment | 2h | Follow setup guide |
| Fri | Clone and run notebooks | 2h | [GitHub](https://github.com/GokuMohandas/Made-With-ML) |
| Sat | Complete Design sections | 3h | [Product](https://madewithml.com/courses/mlops/product-design/) + [Systems](https://madewithml.com/courses/mlops/systems-design/) |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Commands to Run:**
```bash
# Clone the repository
git clone https://github.com/GokuMohandas/Made-With-ML.git
cd Made-With-ML

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install pre-commit hooks
pre-commit install
```

**Deliverables:**
- [ ] Working development environment
- [ ] Understanding of project scope
- [ ] Design document draft

---

### Week 2: Data Pipeline

**Goals:**
- Understand data preparation
- Perform EDA
- Build preprocessing pipeline

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Data Preparation | 1.5h | [Preparation](https://madewithml.com/courses/mlops/preparation/) |
| Wed | EDA | 2h | [EDA](https://madewithml.com/courses/mlops/exploratory-data-analysis/) |
| Fri | Preprocessing | 2h | [Preprocessing](https://madewithml.com/courses/mlops/preprocessing/) |
| Sat | Build data pipeline | 3h | Implement data.py |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Key Concepts:**
- Data quality checks
- Feature engineering
- Data validation

**Deliverables:**
- [ ] Data pipeline implemented
- [ ] EDA completed
- [ ] Preprocessing functions working

---

### Real-World Example: Airbnb's Data Quality Framework

**Problem:** Airbnb had inconsistent data causing ML model failures.

**Solution:** Built automated data validation with Great Expectations.

**Results:** 
- 90% reduction in data quality issues
- Faster debugging when issues occurred
- Higher trust in ML predictions

**What You'll Build:** Similar validation pipeline in your project.

---

### Week 3-4: Model Training and Tracking

**Goals:**
- Train PyTorch models
- Set up experiment tracking with MLflow
- Implement hyperparameter tuning

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Training lesson | 1.5h | [Training](https://madewithml.com/courses/mlops/training/) |
| Wed | Implement training script | 2h | train.py |
| Fri | Experiment Tracking | 2h | [Tracking](https://madewithml.com/courses/mlops/experiment-tracking/) |
| Sat | MLflow setup | 3h | Run MLflow server |
| Sun | Review and plan | 1h | Update TRACKING.md |

**MLflow Commands:**
```bash
# Start MLflow server
mlflow server -h 0.0.0.0 -p 8080 --backend-store-uri sqlite:///mlflow.db

# View at http://localhost:8080
```

**Key Concepts:**
- PyTorch training loop
- MLflow experiment tracking
- Model versioning

**Deliverables:**
- [ ] Trained PyTorch model
- [ ] MLflow experiments logged
- [ ] Model artifacts saved

---

### Real-World Example: Spotify's Experiment Tracking

**Problem:** Thousands of ML experiments running simultaneously with no easy way to compare.

**Solution:** Centralized experiment tracking with custom tools integrated with MLflow.

**Results:**
- 60% faster experiment iteration
- Easy comparison across experiments
- Reproducible results

**What You'll Build:** MLflow tracking system similar to Spotify's approach.

---

### Week 5-6: Evaluation and Tuning

**Goals:**
- Implement evaluation metrics
- Perform hyperparameter tuning
- Optimize model performance

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Tuning lesson | 1.5h | [Tuning](https://madewithml.com/courses/mlops/tuning/) |
| Wed | Implement tuning | 2h | tune.py |
| Fri | Evaluation lesson | 2h | [Evaluation](https://madewithml.com/courses/mlops/evaluation/) |
| Sat | Complete evaluation | 3h | evaluate.py |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Key Concepts:**
- Hyperparameter search
- Cross-validation
- Metric selection

**Deliverables:**
- [ ] Hyperparameter tuning implemented
- [ ] Evaluation metrics computed
- [ ] Best model selected

---

### Real-World Example: Netflix's Model Evaluation

**Problem:** Need to evaluate models across multiple dimensions (accuracy, engagement, diversity).

**Solution:** Multi-objective evaluation with A/B testing infrastructure.

**Results:**
- 250+ A/B tests per year
- Statistical rigor in model selection
- Data-driven decisions

**What You'll Build:** Evaluation framework that considers multiple metrics.

---

### Week 7-8: Serving and Testing

**Goals:**
- Serve model via API
- Write comprehensive tests
- Understand testing strategies

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Serving lesson | 1.5h | [Serving](https://madewithml.com/courses/mlops/serving/) |
| Wed | Implement API | 2h | serve.py |
| Fri | Testing lesson | 2h | [Testing](https://madewithml.com/courses/mlops/testing/) |
| Sat | Write tests | 3h | tests/ directory |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Testing Commands:**
```bash
# Run tests
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov madewithml --cov-report html
```

**Key Concepts:**
- Ray Serve for model serving
- Unit tests, data tests, model tests
- Test coverage

**Deliverables:**
- [ ] Model serving endpoint
- [ ] Test suite with good coverage
- [ ] All tests passing

---

### Real-World Example: Uber's Model Serving Infrastructure

**Problem:** Need to serve millions of ML predictions with sub-100ms latency.

**Solution:** Built model serving platform with:
- Real-time feature computation
- Model versioning and A/B testing
- Automatic scaling based on demand

**Results:**
- 50ms average latency
- Millions of predictions per second
- 99.9% availability

**What You'll Build:** Model serving API similar to Uber's approach.

---

### Week 9-10: CI/CD and Production

**Goals:**
- Set up CI/CD pipeline
- Deploy to production
- Implement monitoring

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | CI/CD lesson | 1.5h | [CI/CD](https://madewithml.com/courses/mlops/cicd/) |
| Wed | GitHub Actions setup | 2h | .github/workflows/ |
| Fri | Monitoring lesson | 2h | [Monitoring](https://madewithml.com/courses/mlops/monitoring/) |
| Sat | Deploy to Anyscale/AWS | 3h | Follow deployment guide |
| Sun | Phase retrospective | 1h | Update TRACKING.md |

**CI/CD Commands:**
```bash
# Test workflow locally
act pull_request

# Push to trigger CI/CD
git add .
git commit -m "feat: complete ML pipeline"
git push origin main
```

**Key Concepts:**
- GitHub Actions workflows
- Continuous training
- Model monitoring

**Deliverables:**
- [ ] CI/CD pipeline working
- [ ] Model deployed to production
- [ ] Monitoring dashboard

---

### Real-World Example: Netflix's Production ML Pipeline

**Problem:** Need to deploy ML models safely at scale with 230M+ users.

**Solution:** Built comprehensive MLOps pipeline with:
- Automated testing and validation
- Canary deployments
- Real-time monitoring and alerting
- Automatic rollback on issues

**Results:**
- 10x faster deployment cycles
- Near-zero downtime
- Continuous improvement

**What You'll Build:** Production-ready ML pipeline with monitoring.

---

## Project Requirements

Complete the project in `projects/01_production_ml/`:

### Minimum Requirements
- [ ] PyTorch model trained
- [ ] MLflow experiment tracking
- [ ] API endpoint for predictions
- [ ] Unit tests for core functions
- [ ] README with setup instructions

### Stretch Goals
- [ ] CI/CD pipeline with GitHub Actions
- [ ] Deployed to cloud (Anyscale, AWS, or GCP)
- [ ] Monitoring dashboard
- [ ] Model performance dashboard

---

## Key Technologies

| Technology | Purpose | Documentation |
|------------|---------|---------------|
| PyTorch | Deep learning | https://pytorch.org/docs/ |
| MLflow | Experiment tracking | https://mlflow.org/docs/ |
| Ray Serve | Model serving | https://docs.ray.io/en/latest/serve/ |
| GitHub Actions | CI/CD | https://docs.github.com/en/actions |
| pytest | Testing | https://docs.pytest.org/ |

---

## Common Issues and Solutions

### Issue: MLflow not logging experiments
**Solution:** Ensure MLflow server is running and tracking URI is set correctly.

### Issue: Ray Serve not starting
**Solution:** Check Ray installation and cluster status with `ray status`.

### Issue: Tests failing
**Solution:** Run tests with `-v` flag for verbose output to identify the issue.

### Issue: GPU not detected
**Solution:** Check CUDA installation with `nvidia-smi` and PyTorch with `torch.cuda.is_available()`.

---

## Assessment Criteria

You are ready for Phase 2 when you can answer:

- [ ] How do you set up experiment tracking for an ML project?
- [ ] What is the difference between unit, data, and model tests?
- [ ] How do you serve a PyTorch model via API?
- [ ] What are the components of a CI/CD pipeline for ML?
- [ ] How do you monitor a deployed model?

---

## Next Steps

After completing this phase:

1. **Update TRACKING.md** - Mark all items complete
2. **Push project to GitHub** - Make it part of your portfolio
3. **Write a blog post** - Document your learnings
4. **Start Phase 2** - Move to Data Engineering

---

## Resources

- [Made With ML Course](https://madewithml.com/)
- [Made With ML GitHub](https://github.com/GokuMohandas/Made-With-ML)
- [PyTorch Tutorials](https://pytorch.org/tutorials/)
- [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
- [Ray Documentation](https://docs.ray.io/)

---

## FAQ

**Q: Can I use TensorFlow instead of PyTorch?**
A: The course is designed for PyTorch. If you want to use TensorFlow, you will need to adapt the code yourself.

**Q: Do I need Anyscale for deployment?**
A: Anyscale is optional. You can deploy locally or to any cloud provider.

**Q: How long should each lesson take?**
A: Each lesson takes 1-3 hours depending on your pace and familiarity with the concepts.

---

**Good luck with Phase 1! Remember to update your progress in TRACKING.md weekly.**
