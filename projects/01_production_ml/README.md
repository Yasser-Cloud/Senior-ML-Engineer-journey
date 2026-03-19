# Production ML Project

> Complete ML application with PyTorch, MLflow, and deployment

---

## Project Overview

This project demonstrates production ML practices learned in Phase 1 (Made With ML).

**Skills Demonstrated:**
- PyTorch model training
- MLflow experiment tracking
- Model serving with Ray Serve
- Testing (unit, data, model)
- CI/CD pipeline
- Production deployment

---

## Project Structure

```
01_production_ml/
├── README.md
├── requirements.txt
├── setup.py
├── pyproject.toml
│
├── config/
│   └── config.py
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
│
├── src/
│   ├── __init__.py
│   ├── data.py          # Data processing
│   ├── train.py         # Training script
│   ├── evaluate.py      # Evaluation
│   ├── model.py         # Model definition
│   ├── predict.py       # Prediction
│   └── serve.py         # Model serving
│
├── notebooks/
│   └── exploration.ipynb
│
├── tests/
│   ├── test_data.py
│   ├── test_model.py
│   └── test_api.py
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
└── docs/
    └── architecture.md
```

---

## Quick Start

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run training
python src/train.py

# Start MLflow server
mlflow server -h 0.0.0.0 -p 8080

# Run predictions
python src/predict.py --input data/test.json

# Run tests
pytest tests/ -v
```

---

## Requirements Checklist

### Minimum
- [ ] Data processing pipeline
- [ ] PyTorch model
- [ ] Training script
- [ ] Evaluation metrics
- [ ] Prediction endpoint
- [ ] Basic tests
- [ ] README documentation

### Production
- [ ] MLflow experiment tracking
- [ ] Model versioning
- [ ] Comprehensive test suite
- [ ] CI/CD pipeline
- [ ] Model serving
- [ ] Monitoring
- [ ] Deployed to cloud

---

## Key Technologies

| Technology | Purpose |
|------------|---------|
| PyTorch | Model training |
| MLflow | Experiment tracking |
| Ray Serve | Model serving |
| pytest | Testing |
| GitHub Actions | CI/CD |

---

## Learning Resources

- [Made With ML](https://madewithml.com/)
- [PyTorch Documentation](https://pytorch.org/docs/)
- [MLflow Documentation](https://mlflow.org/docs/)

---

## Notes

Use this space to track your progress and learnings:

```
Week 1: 
Week 2:
...
```
