# System Design: LLM RAG System

> TODO: Design a production LLM RAG system

---

## 1. Problem Statement

**TODO: Define the problem**

- What are we building?
- What documents will be indexed?
- What queries will users ask?

---

## 2. Requirements

### Functional Requirements
- [ ] TODO: Answer questions based on document knowledge
- [ ] TODO: Support citation/source tracking
- [ ] TODO: Handle multi-turn conversations

### Non-Functional Requirements

| Requirement | Target |
|-------------|--------|
| Latency | TODO |
| Accuracy | TODO |
| Cost per query | TODO |

---

## 3. Capacity Estimation

### Document Corpus
- Number of documents: TODO
- Average document size: TODO
- Total corpus size: TODO

### Query Load
- Queries per day: TODO
- Peak queries per second: TODO

---

## 4. High-Level Architecture

**TODO: Draw your RAG architecture**

```
User Query
    │
    ▼
┌─────────────────┐
│   Embedding     │  TODO
│   Model         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Vector        │  TODO
│   Store         │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Reranker      │  TODO (optional)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   LLM           │  TODO
│   Generation    │
└─────────────────┘
         │
         ▼
    Answer + Sources
```

---

## 5. Component Design

### Component 1: Embedding Model

**TODO: Choose embedding model**

Options:
- OpenAI embeddings
- Sentence transformers
- Custom fine-tuned

### Component 2: Vector Store

**TODO: Choose vector database**

Options:
- Pinecone
- Qdrant
- Weaviate
- Milvus
- Chroma

### Component 3: LLM

**TODO: Choose LLM**

Options:
- OpenAI GPT-4
- Anthropic Claude
- Open source (Llama, Mistral)

---

## 6. Trade-offs

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Embedding model | TODO | TODO |
| Vector store | TODO | TODO |
| LLM provider | TODO | TODO |
| Chunk size | TODO | TODO |

---

## 7. Evaluation Strategy

**TODO: How will you evaluate RAG quality?**

- Faithfulness
- Answer relevance
- Retrieval accuracy

---

## 8. Summary

**Key Decisions:**
1. TODO
2. TODO

---

## References

- [LLM Case Studies](../../system_design/case_studies/llm_applications.md)
- [Search & Ranking](../../system_design/case_studies/search_ranking.md)
