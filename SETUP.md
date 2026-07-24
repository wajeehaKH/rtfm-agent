# RTFM Agent Setup Guide

This guide explains how to run the RTFM Agent locally using Docker, Redis Stack, and Ollama.

---

# Requirements

Install the following:

- Docker Desktop
- Docker Compose
- Git

Recommended hardware:

- 8GB+ RAM
- 10GB+ free disk space

---

# Clone Repository

```bash
git clone <repository-url>

cd rtfm-agent
```

---

# Start Services

Start all containers:

```bash
docker compose up -d
```

Verify containers:

```bash
docker ps
```

Expected containers:

```
rtfm-app
rtfm-redis
rtfm-ollama
```

---

# Ollama Model Setup

The project uses Ollama for:

1. Generating embeddings
2. Generating answers

Enter the Ollama container:

```bash
docker exec -it rtfm-ollama bash
```

---

## Install Embedding Model

Install the embedding model:

```bash
ollama pull nomic-embed-text
```

This model converts documents and questions into vectors.

---

## Install Chat Model

Install a language model:

```bash
ollama pull llama3.1
```

You can replace this with another Ollama-compatible model.

Example:

```bash
ollama pull mistral
```

---

Exit container:

```bash
exit
```

---

# Document Ingestion

Create a document directory:

```
docs/
```

Example:

```
docs/
 ├── manual.txt
 ├── guide.md
 └── notes.txt
```

---

Run ingestion:

```bash
docker compose exec app python app/ingest.py
```

The ingestion pipeline performs:

```
Documents
    |
    v
Load files
    |
    v
Split into chunks
    |
    v
Generate embeddings
    |
    v
Create Redis vector index
    |
    v
Store vectors
```

Expected output:

```
Ingestion complete
```

---

# Verify Redis Index

Check that the vector index exists:

```bash
docker compose exec redis redis-cli FT._LIST
```

Expected:

```
1) "docs-index"
```

---

# Run API

The API runs on:

```
http://localhost:8000
```

Check application logs:

```bash
docker compose logs -f app
```

Expected:

```
Uvicorn running on http://0.0.0.0:8000
```

---

# Test Chat Endpoint

Example request:

```bash
curl -X POST http://localhost:8000/chat \
-H "Content-Type: application/json" \
-d '{"question":"Explain this document"}'
```

Example response:

```json
{
    "answer": "The document explains..."
}
```

---

# Development Commands

## Restart Application

```bash
docker compose restart app
```

---

## Rebuild Application

Use after changing dependencies:

```bash
docker compose build app

docker compose up -d
```

---

## View Logs

Application:

```bash
docker compose logs -f app
```

Redis:

```bash
docker compose logs -f redis
```

Ollama:

```bash
docker compose logs -f ollama
```

---

# Troubleshooting

## Redis Index Missing

Error:

```
No such index docs-index
```

Solution:

Run ingestion again:

```bash
docker compose exec app python app/ingest.py
```

---

## Ollama Connection Error

Check Ollama container:

```bash
docker ps
```

Test:

```bash
curl http://localhost:11434/api/tags
```

---

## Container Changes Not Visible

Rebuild:

```bash
docker compose down

docker compose build

docker compose up -d
```

---

# Production Notes

Before production deployment:

- Add authentication
- Add environment variables
- Add persistent backups
- Add monitoring
- Add automated ingestion jobs
- Add API rate limiting
