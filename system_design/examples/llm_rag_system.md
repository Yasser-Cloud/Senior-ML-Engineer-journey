# System Design: LLM RAG System

> Production RAG system for document Q&A

---

## 1. Problem Statement

**What are we building?**
A RAG (Retrieval-Augmented Generation) system that allows users to ask questions about a knowledge base of 1 million documents and receive accurate, cited answers.

**Who are the users?**
- Internal employees searching company knowledge
- Customer support agents
- Product teams

**What is the scale?**
- 1 million documents
- 10,000 queries per day
- Sub-second response time required

---

## 2. Requirements

### Functional Requirements
- [ ] Answer questions from knowledge base
- [ ] Provide citations/sources
- [ ] Support multiple query types
- [ ] Allow document updates
- [ ] Conversation memory

### Non-Functional Requirements
| Requirement | Target |
|-------------|--------|
| Latency | < 2 seconds |
| Availability | 99.9% |
| Throughput | 100 queries/min |
| Accuracy | > 85% relevance |

---

## 3. Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    USER INTERFACE                        │
│                   (Web/Slack/Teams)                      │
└────────────────────────┬────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────┐
│                    API GATEWAY                          │
│              (Auth, Rate Limiting, Logging)             │
└────────────────────────┬────────────────────────────────┘
                         │
         ┌───────────────┼───────────────┐
         ▼               ▼               ▼
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│   Query     │  │   Document  │  │   LLM       │
│   Service   │  │   Ingestion │  │   Service   │
└──────┬──────┘  └──────┬──────┘  └──────┬──────┘
       │                │                │
       ▼                ▼                ▼
┌─────────────┐  ┌─────────────┐  ┌─────────────┐
│   Vector    │  │   Embedding │  │   LLM API   │
│   Database  │  │   Service   │  │  (OpenAI)   │
│  (Qdrant)   │  │  (Sentence) │  └─────────────┘
└─────────────┘  └─────────────┘
       │
       ▼
┌─────────────┐  ┌─────────────┐
│  Reranker   │  │  Monitoring │
│   Model     │  │  Dashboard  │
└─────────────┘  └─────────────┘
```

---

## 4. Key Components

### Document Ingestion Pipeline
1. Load documents from sources
2. Chunk documents (500-1000 tokens)
3. Generate embeddings
4. Store in vector database

### Retrieval Pipeline
1. Embed user query
2. Vector similarity search
3. Rerank results
4. Return top-k documents

### Generation Pipeline
1. Combine query + retrieved documents
2. Send to LLM
3. Stream response
4. Add citations

---

## 5. RAG Pipeline

```
Query → Embed → Vector Search → Rerank → LLM → Response + Citations
         │           │            │       │
         ▼           ▼            ▼       ▼
      Embedding   Qdrant    Cross-Encoder  GPT-4
       Model     (Top-20)   (Top-5)      API
```

---

## 6. Data Model

```sql
CREATE TABLE documents (
    id UUID PRIMARY KEY,
    title VARCHAR(500),
    content TEXT,
    source VARCHAR(500),
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

CREATE TABLE chunks (
    id UUID PRIMARY KEY,
    document_id UUID REFERENCES documents(id),
    chunk_index INT,
    content TEXT,
    embedding VECTOR(1536),
    created_at TIMESTAMP
);

CREATE TABLE conversations (
    id UUID PRIMARY KEY,
    user_id UUID,
    messages JSONB,
    created_at TIMESTAMP
);
```

---

## 7. API Design

| Endpoint | Method | Description |
|----------|--------|-------------|
| /query | POST | Submit a question |
| /documents | POST | Upload documents |
| /documents/{id} | DELETE | Delete document |
| /conversations/{id} | GET | Get conversation history |

---

## 8. Trade-offs

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Vector DB | Qdrant | Open source, fast |
| Embedding | OpenAI ada-002 | Quality + cost |
| LLM | GPT-4 | Best quality |
| Chunking | 500 tokens | Balance context vs precision |

---

## 9. Optimization Strategies

### Retrieval Optimization
- Hybrid search (BM25 + vector)
- Query expansion
- Metadata filtering

### Generation Optimization
- Caching similar queries
- Streaming responses
- Batching requests

---

## 10. Monitoring

| Metric | Description |
|--------|-------------|
| Query latency | Time to generate response |
| Retrieval precision | Relevance of retrieved docs |
| LLM token usage | Cost tracking |
| User satisfaction | Feedback scores |

---

## Summary

**Key Decisions:**
1. Hybrid retrieval (BM25 + vector)
2. Reranking for better relevance
3. Streaming responses for UX
4. Conversation memory for context

**Next Steps:**
- [ ] Set up vector database
- [ ] Build ingestion pipeline
- [ ] Implement retrieval
- [ ] Add LLM integration
