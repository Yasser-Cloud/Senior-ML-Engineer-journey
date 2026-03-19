# Technical Interview Questions

> Technical questions for Senior ML Engineer interviews

---

## ML Fundamentals

### Q1: Explain the bias-variance tradeoff.

**Answer:**
- **Bias**: Error from incorrect assumptions in the model
- **Variance**: Error from sensitivity to small fluctuations in training data
- **Tradeoff**: As model complexity increases, bias decreases but variance increases
- **Goal**: Find the optimal balance that minimizes total error

---

### Q2: What is cross-validation and why use it?

**Answer:**
- Splits data into K folds
- Trains on K-1 folds, validates on remaining fold
- Repeats K times with different validation folds
- Reports average performance across all folds
- Benefits: More reliable estimate, uses all data for validation

---

### Q3: Explain regularization (L1 vs L2).

**Answer:**

| Aspect | L1 (Lasso) | L2 (Ridge) |
|--------|------------|------------|
| Penalty | Absolute values | Squared values |
| Effect | Feature selection | Weight shrinkage |
| Sparsity | Can zero out weights | All weights non-zero |
| Use case | Feature selection | Prevent overfitting |

---

### Q4: How do you handle imbalanced datasets?

**Techniques:**
1. **Resampling**: Oversample minority or undersample majority
2. **Class weights**: Adjust loss function
3. **SMOTE**: Synthetic minority oversampling
4. **Different metrics**: Use F1, AUC instead of accuracy
5. **Ensemble methods**: Balanced bagging, boosting

---

### Q5: Explain gradient descent variants.

**Answer:**

| Variant | Description | Use Case |
|---------|-------------|----------|
| Batch GD | Uses all data | Small datasets |
| SGD | Uses one sample | Large datasets |
| Mini-batch | Uses subset | General purpose |
| Momentum | Adds velocity | Faster convergence |
| Adam | Adaptive learning | Default choice |

---

## Deep Learning

### Q6: Explain the transformer architecture.

**Key Components:**
1. **Self-attention**: Computes attention between all positions
2. **Multi-head attention**: Multiple attention operations in parallel
3. **Position encoding**: Adds positional information
4. **Feed-forward networks**: Processes attention outputs
5. **Layer normalization**: Stabilizes training

---

### Q7: What is transfer learning?

**Answer:**
- Pre-train model on large dataset
- Fine-tune on specific task
- Benefits: Less data needed, faster training, better performance
- Examples: BERT, GPT, ResNet

---

### Q8: How do you prevent overfitting in deep learning?

**Techniques:**
1. **Dropout**: Randomly zero activations during training
2. **Batch normalization**: Normalizes layer inputs
3. **Data augmentation**: Increase training data diversity
4. **Early stopping**: Stop when validation loss increases
5. **Weight decay**: L2 regularization
6. **Smaller model**: Reduce model capacity

---

## MLOps Questions

### Q9: How do you version ML models?

**Answer:**
1. **Model artifacts**: Save in versioned storage (S3, MLflow)
2. **Code versioning**: Git for training code
3. **Data versioning**: DVC or similar tools
4. **Configuration**: Version hyperparameters and configs
5. **Metadata**: Track experiments with MLflow

---

### Q10: What metrics do you monitor in production?

**Categories:**

| Category | Metrics |
|----------|---------|
| Model | Accuracy, latency, throughput |
| Data | Drift, schema changes, volume |
| System | CPU, memory, GPU utilization |
| Business | Revenue impact, user engagement |

---

### Q11: How do you handle model drift?

**Answer:**
1. **Detection**: Monitor feature and prediction distributions
2. **Alerting**: Set thresholds for drift metrics
3. **Retraining**: Schedule regular retraining
4. **A/B testing**: Compare new vs old models
5. **Canary deployment**: Gradual rollout of new models

---

## System Design Questions

### Q12: Design a real-time ML inference system.

**Key Components:**
1. **API Gateway**: Authentication, rate limiting
2. **Feature Store**: Serve features in real-time
3. **Model Server**: Serve model predictions
4. **Cache**: Cache predictions and features
5. **Monitoring**: Track performance and drift
6. **Load Balancer**: Distribute traffic

---

### Q13: How would you scale model training?

**Approaches:**
1. **Data parallelism**: Split data across GPUs
2. **Model parallelism**: Split model across GPUs
3. **Mixed precision**: Use FP16 for speed
4. **Gradient accumulation**: Handle large batches
5. **Distributed training**: Multi-node training

---

## Coding Questions

### Q14: Implement a simple neural network forward pass.

```python
import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def forward_pass(X, W1, b1, W2, b2):
    # Hidden layer
    z1 = np.dot(X, W1) + b1
    a1 = sigmoid(z1)
    
    # Output layer
    z2 = np.dot(a1, W2) + b2
    a2 = sigmoid(z2)
    
    return a2

# Example usage
X = np.random.randn(10, 5)  # 10 samples, 5 features
W1 = np.random.randn(5, 10) # Hidden layer weights
b1 = np.zeros(10)
W2 = np.random.randn(10, 1) # Output layer weights
b2 = np.zeros(1)

output = forward_pass(X, W1, b1, W2, b2)
print(output.shape)  # (10, 1)
```

---

### Q15: Implement accuracy, precision, recall, F1.

```python
def compute_metrics(y_true, y_pred):
    # True Positives, False Positives, False Negatives
    tp = np.sum((y_true == 1) & (y_pred == 1))
    fp = np.sum((y_true == 0) & (y_pred == 1))
    fn = np.sum((y_true == 1) & (y_pred == 0))
    tn = np.sum((y_true == 0) & (y_pred == 0))
    
    # Metrics
    accuracy = (tp + tn) / (tp + fp + fn + tn)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0
    
    return {
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1
    }
```

---

## LLM Questions

### Q16: Explain RAG (Retrieval-Augmented Generation).

**Answer:**
1. **Query**: User submits a question
2. **Retrieval**: Find relevant documents from knowledge base
3. **Context**: Combine query with retrieved documents
4. **Generation**: LLM generates answer using context
5. **Benefits**: Access to current information, reduced hallucination

---

### Q17: What is fine-tuning vs. prompt engineering?

| Aspect | Fine-tuning | Prompt Engineering |
|--------|-------------|-------------------|
| Cost | High | Low |
| Time | Days/weeks | Minutes/hours |
| Data needed | Thousands of examples | Few examples |
| Flexibility | Model-specific | Any model |
| Use case | Specialized tasks | General tasks |

---

## Tips

1. **Structure your answers** - Start with definition, then details
2. **Use examples** - Concrete examples show understanding
3. **Know trade-offs** - Senior engineers understand alternatives
4. **Be honest** - It's okay to say "I'm not sure, but I would..."
5. **Ask clarifying questions** - Shows thorough thinking

---

**Practice these questions aloud before your interview!**
