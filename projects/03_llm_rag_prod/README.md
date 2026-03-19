# Production LLM RAG Project

> Production LLM system with RAG and fine-tuning

---

## Project Overview

This project demonstrates production LLM skills learned in Phase 3 (LLM Twin Course).

**Skills Demonstrated:**
- Advanced RAG with reranking
- Fine-tuning with LoRA/QLoRA
- LLM evaluation with Opik
- SageMaker deployment
- LLM monitoring

---

## Project Structure

```
03_llm_rag_prod/
├── README.md
├── requirements.txt
│
├── config/
│   └── config.yaml
│
├── data/
│   ├── documents/
│   ├── embeddings/
│   └── training/
│
├── src/
│   ├── rag/
│   │   ├── retriever.py
│   │   ├── reranker.py
│   │   └── generator.py
│   ├── finetune/
│   │   ├── prepare_data.py
│   │   ├── train.py
│   │   └── merge.py
│   ├── evaluation/
│   │   └── evaluate.py
│   └── serve/
│       └── api.py
│
├── notebooks/
│   ├── rag_exploration.ipynb
│   └── finetune_exploration.ipynb
│
├── tests/
│   ├── test_rag.py
│   └── test_finetune.py
│
└── deployment/
    ├── sagemaker/
    │   └── deploy.py
    └── monitoring/
        └── dashboard.yaml
```

---

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Set up vector store
python src/rag/retriever.py --setup

# Run RAG query
python src/rag/generator.py --query "your question"

# Fine-tune model
python src/finetune/train.py --config config/config.yaml

# Evaluate
python src/evaluation/evaluate.py

# Serve API
python src/serve/api.py
```

---

## Requirements Checklist

### Minimum
- [ ] RAG system with basic retrieval
- [ ] Model fine-tuned
- [ ] Evaluation metrics
- [ ] Prediction API

### Production
- [ ] Reranking implemented
- [ ] Hybrid search
- [ ] Evaluation framework (Opik)
- [ ] SageMaker deployment
- [ ] Monitoring dashboard

---

## Key Technologies

| Technology | Purpose |
|------------|---------|
| PyTorch | Model training |
| Hugging Face | Models and datasets |
| LangChain | LLM orchestration |
| Qdrant/Pinecone | Vector database |
| Opik | Evaluation |
| SageMaker | Deployment |

---

## Learning Resources

- [LLM Twin Course](https://github.com/decodingai-magazine/llm-twin-course)
- [Hugging Face Documentation](https://huggingface.co/docs)
- [LangChain Documentation](https://python.langchain.com/docs)

---

## Notes

Use this space to track your progress and learnings.
