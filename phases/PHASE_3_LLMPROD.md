# Phase 3: Production LLMs with LLM Twin Course

> Build production-grade LLM systems with advanced RAG and fine-tuning

**Duration:** 2 months (10 weeks)
**Primary Resource:** [LLM Twin Course](https://github.com/decodingai-magazine/llm-twin-course)
**Framework:** PyTorch
**Difficulty:** Intermediate-Advanced

---

## Learning Objectives

By the end of this phase, you will be able to:

- [ ] Build advanced RAG systems with reranking
- [ ] Fine-tune LLMs with LoRA/QLoRA
- [ ] Evaluate LLM systems with Opik
- [ ] Deploy LLMs to SageMaker
- [ ] Implement LLM monitoring

---

## Prerequisites Check

Before starting, ensure you have:

- [ ] Completed Phase 1 and 2
- [ ] LLM Zoomcamp completed (you have done this)
- [ ] AWS account for SageMaker
- [ ] Understanding of transformers
- [ ] PyTorch experience from Phase 1

---

## Learn from Real Systems

As you progress through this phase, you'll learn patterns used by top companies:

| Company | What You'll Learn | Key Result |
|---------|------------------|------------|
| **GitHub** | Code LLM, context management | 40% code acceptance rate |
| **Meta** | Code Llama, open-source LLMs | State-of-art code generation |
| **Salesforce** | Enterprise LLM deployment | 150K+ companies using AI |
| **Notion** | RAG with workspace context | 10x productivity improvement |

**Why This Matters:** These companies are pushing LLMs into production at scale. Their patterns will inform your architectural decisions.

See detailed case studies in:
- [LLM Applications](../system_design/case_studies/llm_applications.md)
- [Search & Ranking](../system_design/case_studies/search_ranking.md)

---

## How This Differs from LLM Zoomcamp

| Aspect | LLM Zoomcamp | LLM Twin Course |
|--------|--------------|-----------------|
| RAG | Basic retrieval | Advanced with reranking |
| Fine-tuning | Not covered | LoRA, QLoRA covered |
| Deployment | Local/Gradio | SageMaker production |
| Evaluation | Basic metrics | Opik framework |
| Monitoring | Basic | Production monitoring |

You have done LLM Zoomcamp, so you have the foundations. This course takes you to production level.

---

## Course Structure

LLM Twin Course covers:

```
Lessons 1-3: RAG Fundamentals
   - Vector search review
   - Embedding strategies
   - Retrieval optimization

Lessons 4-5: Advanced RAG
   - Reranking
   - Hybrid search
   - Query optimization

Lessons 6-7: Fine-tuning
   - LoRA fundamentals
   - QLoRA for efficient training
   - Dataset preparation

Lesson 8: Evaluation
   - Opik framework
   - LLM-as-judge
   - Automated evaluation

Lessons 9-10: Deployment
   - SageMaker setup
   - Model deployment
   - Auto-scaling

Lessons 11-12: Production
   - Monitoring
   - Drift detection
   - Maintenance
```

---

## Weekly Schedule

### Week 1-2: Advanced RAG

**Goals:**
- Review RAG fundamentals
- Implement advanced retrieval
- Add reranking

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | RAG review | 2h | LLM Twin Lessons 1-3 |
| Wed | Advanced retrieval | 2h | Your code |
| Fri | Reranking implementation | 2h | Your code |
| Sat | Hybrid search | 4h | Your RAG system |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Reranking Code Pattern:**
```python
from sentence_transformers import CrossEncoder

# Load reranker
reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')

# Rerank results
query = "your query"
documents = ["doc1", "doc2", "doc3"]
pairs = [(query, doc) for doc in documents]
scores = reranker.predict(pairs)

# Sort by score
ranked_docs = sorted(zip(documents, scores), key=lambda x: x[1], reverse=True)
```

**Key Concepts:**
- BM25 + semantic hybrid search
- Cross-encoder reranking
- Query expansion
- Chunking strategies

**Deliverables:**
- [ ] Advanced RAG pipeline
- [ ] Reranking implemented
- [ ] Hybrid search working

---

### Real-World Example: Notion AI's RAG System

**Problem:** Help users find and interact with their workspace content using natural language.

**Solution:** Built RAG system with workspace-aware context and semantic search.

**Results:**
- 5x faster document retrieval
- 10x productivity improvement
- High user adoption

**What You'll Build:** RAG system similar to Notion AI's approach.

---

### Week 3-4: Fine-tuning

**Goals:**
- Understand LoRA/QLoRA
- Prepare fine-tuning dataset
- Fine-tune a model

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | LoRA fundamentals | 2h | LLM Twin Lessons 6-7 |
| Wed | Dataset preparation | 2h | Your data |
| Fri | QLoRA setup | 2h | Your code |
| Sat | Training pipeline | 4h | Your training |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Fine-tuning Code Pattern:**
```python
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import LoraConfig, get_peft_model

# Load base model
model = AutoModelForCausalLM.from_pretrained("model_name")
tokenizer = AutoTokenizer.from_pretrained("model_name")

# Configure LoRA
lora_config = LoraConfig(
    r=16,
    lora_alpha=32,
    target_modules=["q_proj", "v_proj"],
    lora_dropout=0.05,
    bias="none"
)

# Apply LoRA
model = get_peft_model(model, lora_config)

# Train with your data
# ... training code ...
```

**Key Concepts:**
- Parameter-efficient fine-tuning
- LoRA vs full fine-tuning
- QLoRA for consumer GPUs
- Dataset formatting

**Deliverables:**
- [ ] Fine-tuning dataset prepared
- [ ] LoRA/QLoRA configured
- [ ] Model fine-tuned

---

### Real-World Example: GitHub Copilot's Training Pipeline

**Problem:** Train code LLM that understands multiple programming languages and contexts.

**Solution:** Fine-tuned model on billions of lines of public code with context-aware training.

**Results:**
- 40% code acceptance rate
- Supports 20+ languages
- 1M+ developers using it

**What You'll Build:** Fine-tuning pipeline similar to GitHub's approach.

---

### Week 5-6: Evaluation

**Goals:**
- Set up Opik evaluation
- Implement LLM-as-judge
- Create evaluation pipeline

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Opik setup | 2h | LLM Twin Lesson 8 |
| Wed | Evaluation metrics | 2h | Your metrics |
| Fri | LLM-as-judge | 2h | Your judge |
| Sat | Complete evaluation framework | 4h | Your framework |
| Sun | Review and plan | 1h | Update TRACKING.md |

**Opik Setup:**
```python
from opik import track

@track()
def rag_pipeline(query):
    # Your RAG code
    return response

# Log and evaluate
opik.log_experiment(
    name="rag_evaluation",
    dataset=eval_dataset,
    pipeline=rag_pipeline
)
```

**Key Concepts:**
- Automated evaluation
- LLM-as-judge
- Ground truth comparison
- Human-in-the-loop evaluation

**Deliverables:**
- [ ] Opik set up
- [ ] Evaluation metrics defined
- [ ] Evaluation pipeline working

---

### Week 7-8: SageMaker Deployment

**Goals:**
- Set up AWS SageMaker
- Deploy fine-tuned model
- Configure auto-scaling

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | SageMaker basics | 2h | AWS Docs |
| Wed | Model deployment | 2h | Your deployment |
| Fri | Endpoint testing | 2h | Your tests |
| Sat | Auto-scaling config | 4h | Your config |
| Sun | Review and plan | 1h | Update TRACKING.md |

**SageMaker Deployment:**
```python
import sagemaker
from sagemaker.huggingface import HuggingFaceModel

# Create model
huggingface_model = HuggingFaceModel(
    model_data="s3://bucket/model.tar.gz",
    role="SageMakerRole",
    transformers_version="4.26",
    pytorch_version="1.13",
    py_version="py39"
)

# Deploy
predictor = huggingface_model.deploy(
    initial_instance_count=1,
    instance_type="ml.g5.xlarge"
)

# Predict
response = predictor.predict({"inputs": "Hello world"})
```

**Key Concepts:**
- SageMaker endpoints
- Instance types
- Auto-scaling policies
- Cost optimization

**Deliverables:**
- [ ] SageMaker set up
- [ ] Model deployed
- [ ] Endpoint working

---

### Real-World Example: Salesforce's Enterprise LLM Deployment

**Problem:** Deploy LLMs for 150K+ companies with strict security and compliance requirements.

**Solution:** Built enterprise-grade LLM platform with:
- Multiple LLM providers
- Security controls and audit logs
- Custom fine-tuning per customer
- Cost optimization

**Results:**
- 150K+ companies using AI
- Enterprise-grade security
- Flexible deployment options

**What You'll Build:** Production deployment with security and monitoring.

---

### Week 9-10: Monitoring and Production

**Goals:**
- Implement LLM monitoring
- Set up drift detection
- Complete production setup

**Tasks:**
| Day | Task | Time | Link |
|-----|------|------|------|
| Mon | Monitoring setup | 2h | LLM Twin Lessons 11-12 |
| Wed | Drift detection | 2h | Your monitoring |
| Fri | Alerting | 2h | Your alerts |
| Sat | Final integration | 4h | Your system |
| Sun | Phase retrospective | 1h | Update TRACKING.md |

**Key Concepts:**
- LLM monitoring metrics
- Drift detection
- A/B testing for LLMs
- Fallback strategies

**Deliverables:**
- [ ] Monitoring dashboard
- [ ] Drift detection working
- [ ] Production-ready system

---

### Real-World Example: OpenAI's Production Monitoring

**Problem:** Monitor millions of API calls with varying quality and safety requirements.

**Solution:** Built comprehensive monitoring with:
- Real-time quality metrics
- Safety and content filtering
- Usage analytics
- Cost tracking

**Results:**
- 99.9% uptime
- Real-time issue detection
- Continuous quality improvement

**What You'll Build:** LLM monitoring system similar to OpenAI's approach.

---

## Project Requirements

Complete the project in `projects/03_llm_rag_prod/`:

### Minimum Requirements
- [ ] RAG system with reranking
- [ ] Fine-tuned model
- [ ] Evaluation framework
- [ ] README with setup instructions

### Stretch Goals
- [ ] Deployed to SageMaker
- [ ] Monitoring implemented
- [ ] Production documentation

---

## Key Technologies

| Technology | Purpose | Documentation |
|------------|---------|---------------|
| Hugging Face | Models and datasets | https://huggingface.co/docs |
| LangChain | LLM orchestration | https://python.langchain.com/docs |
| Opik | Evaluation | https://www.comet.com/site/products/opik/ |
| SageMaker | Cloud deployment | https://docs.aws.amazon.com/sagemaker/ |
| PEFT | Parameter-efficient fine-tuning | https://huggingface.co/docs/peft |

---

## Cost Management

### AWS SageMaker
- g5.xlarge: ~$1.40/hour
- Use spot instances for 60-70% savings
- Set up auto-scaling to minimize costs

### Hugging Face
- Free tier for inference
- Consider Pro for more compute

### OpenAI/Other LLM APIs
- Monitor usage carefully
- Set spending limits

---

## Common Issues

### Issue: CUDA out of memory during fine-tuning
**Solution:** Use QLoRA with 4-bit quantization, reduce batch size, or use gradient checkpointing.

### Issue: SageMaker endpoint failing
**Solution:** Check CloudWatch logs, ensure model tarball is correct format.

### Issue: RAG retrieval not relevant
**Solution:** Improve chunking strategy, add reranking, or fine-tune embeddings.

---

## Assessment Criteria

You are ready for Phase 4 when you can answer:

- [ ] How do you implement reranking in RAG?
- [ ] What is LoRA and why use it?
- [ ] How do you evaluate an LLM system?
- [ ] How do you deploy an LLM to production?
- [ ] How do you monitor an LLM in production?

---

## Next Steps

After completing this phase:

1. **Update TRACKING.md** - Mark all items complete
2. **Deploy your LLM system** - Make it live
3. **Start Phase 4** - Move to System Design

---

## Resources

- [LLM Twin Course](https://github.com/decodingai-magazine/llm-twin-course)
- [Hugging Face Documentation](https://huggingface.co/docs)
- [LangChain Documentation](https://python.langchain.com/docs)
- [SageMaker Documentation](https://docs.aws.amazon.com/sagemaker/)
- [PEFT Documentation](https://huggingface.co/docs/peft)

---

**Good luck with Phase 3! Remember to update your progress in TRACKING.md weekly.**
