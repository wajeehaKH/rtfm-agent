# RTFM Agent Architecture

## Overview

RTFM Agent is a Retrieval Augmented Generation (RAG) system designed to answer questions using information stored in user-provided documents.

The system combines:

- Document processing
- Vector embeddings
- Semantic search
- Local Large Language Models (LLMs)

The complete pipeline runs locally using Docker containers.

---

# High Level Architecture

```
                         +----------------+
                         |   Documents    |
                         | txt / md / pdf  |
                         +--------+-------+
                                  |
                                  v
                         +----------------+
                         | Document Loader|
                         +--------+-------+
                                  |
                                  v
                         +----------------+
                         |    Chunker     |
                         +--------+-------+
                                  |
                                  v
                         +----------------+
                         | Ollama Embedder|
                         | nomic-embed    |
                         +--------+-------+
                                  |
                                  v
                         +----------------+
                         | Redis Vector DB|
                         | Vector Search  |
                         +----------------+


User
 |
 |
 v

+----------------+
| FastAPI API    |
+-------+--------+
        |
        v
+----------------+
| RAG Pipeline   |
+-------+--------+
        |
        |
        +----------------+
        |                |
        v                v
 Redis Search       Ollama LLM
 Retrieve Context   Generate Answer
        |                |
        +-------+--------+
                |
                v
          Final Response
```

---

# Components

## 1. FastAPI Application

Location:

```
app/main.py
```

Responsibilities:

- Expose HTTP endpoints
- Receive user questions
- Trigger RAG pipeline
- Return generated responses

Main endpoint:

```
POST /chat
```

Example request:

```json
{
  "question": "What is this document about?"
}
```

---

# 2. Ingestion Pipeline

Location:

```
app/ingest.py
```

The ingestion pipeline prepares documents for search.

Flow:

```
Documents
    |
    v
Loader
    |
    v
Chunker
    |
    v
Embedding Generator
    |
    v
Redis Storage
```

---

## Document Loader

Location:

```
app/ingestion/loader.py
```

Responsibilities:

- Read source documents
- Convert files into text
- Prepare content for processing

---

## Text Chunker

Location:

```
app/ingestion/chunker.py
```

Responsibilities:

- Split large documents into smaller pieces
- Create searchable units
- Preserve document context

Example:

Before:

```
Large 50 page document
```

After:

```
Chunk 1
Chunk 2
Chunk 3
...
```

---

## Embedding Generator

Location:

```
app/ingestion/embeddings.py
```

Responsibilities:

- Convert text into numerical vectors
- Use Ollama embedding models

Current model:

```
nomic-embed-text
```

Example:

Text:

```
Redis stores data in memory
```

becomes:

```
[0.021, -0.145, 0.334, ...]
```

---

# 3. Redis Vector Database

Location:

```
app/redis_client/
```

Redis Stack provides:

- Vector storage
- Similarity search
- Document metadata storage

Stored data:

```
{
    content: "document chunk",
    embedding: [vector values],
    metadata: {}
}
```

---

## Redis Index

The system creates:

```
docs-index
```

The index allows vector similarity queries.

Example:

User asks:

```
How does authentication work?
```

Redis finds:

```
chunks with similar meaning
```

---

# 4. RAG Pipeline

Location:

```
app/rag/pipeline.py
```

The RAG pipeline connects search and generation.

Flow:

```
Question
   |
   v
Create Question Embedding
   |
   v
Search Redis
   |
   v
Retrieve Relevant Chunks
   |
   v
Build Prompt
   |
   v
Send Context To LLM
   |
   v
Generate Answer
```

---

# 5. Ollama Service

Container:

```
rtfm-ollama
```

Responsibilities:

## Embeddings

Model:

```
nomic-embed-text
```

Used for:

- Document vectors
- Question vectors


## Text Generation

Example models:

```
llama3.1
mistral
```

Used for:

- Answer generation
- Reasoning over retrieved context

---

# Docker Architecture

The application runs as three independent services.

```
+--------------------------------+
| Docker Compose                 |
|                                |
|                                |
| +-----------+                  |
| | FastAPI   |                  |
| | app       |                  |
| +-----+-----+                  |
|       |                        |
|       |                        |
| +-----v-----+    +-----------+ |
| | Redis     |    | Ollama    | |
| | Vector DB |    | LLM       | |
| +-----------+    +-----------+ |
|                                |
+--------------------------------+
```

---

# Data Flow

## Ingestion

1. User adds documents
2. Loader reads files
3. Chunker splits text
4. Ollama generates embeddings
5. Redis stores vectors
6. Redis creates searchable index


## Question Answering

1. User sends question
2. API receives request
3. Question converted into vector
4. Redis performs similarity search
5. Relevant chunks returned
6. Context added to prompt
7. Ollama generates answer
8. API returns response

---

# Design Decisions

## Why Redis?

Advantages:

- Fast vector search
- Simple deployment
- Docker friendly
- Supports metadata filtering


## Why Ollama?

Advantages:

- No external API dependency
- Local execution
- Privacy friendly
- Supports multiple models


## Why RAG?

Advantages:

- Reduces hallucination
- Uses private documents
- Updates knowledge without retraining models

---

# Future Architecture Improvements

Possible extensions:

- Automatic document monitoring
- Background ingestion workers
- Conversation memory
- Multiple vector indexes
- User authentication
- Web frontend
- Streaming responses
- Agent tools
- Evaluation pipeline
