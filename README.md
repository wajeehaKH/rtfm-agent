# RTFM Agent

A local Retrieval Augmented Generation (RAG) agent built using FastAPI, Redis Vector Search, and Ollama.

The project allows users to ingest documents, create vector embeddings, search relevant information, and generate answers using a local LLM.

No external AI API key is required.

---

## Features

- Local LLM inference with Ollama
- Local embedding generation
- Document ingestion pipeline
- Text chunking
- Vector similarity search
- Redis Stack vector database
- RAG question answering
- Fully Dockerized deployment

---

## Architecture

```
                 Documents
                     |
                     v
              Document Loader
                     |
                     v
                Text Chunker
                     |
                     v
          Ollama Embedding Model
                     |
                     v
              Redis Vector Store


User Question
       |
       v
Question Embedding
       |
       v
Redis Similarity Search
       |
       v
Relevant Context
       |
       v
Prompt Construction
       |
       v
Ollama LLM
       |
       v
Final Answer
```

---

## Tech Stack

| Component | Technology |
|---|---|
| API | FastAPI |
| Language | Python |
| Vector Database | Redis Stack |
| Embeddings | Ollama nomic-embed-text |
| LLM Runtime | Ollama |
| Containers | Docker Compose |

---

## Project Structure

```
rtfm-agent/

├── app/
│
│   ├── ingestion/
│   │   ├── loader.py
│   │   ├── chunker.py
│   │   └── embeddings.py
│
│   ├── redis_client/
│   │   ├── client.py
│   │   ├── index.py
│   │   ├── storage.py
│   │   └── search.py
│
│   ├── rag/
│   │   └── pipeline.py
│
│   ├── llm/
│   │   └── ollama_client.py
│
│   ├── ingest.py
│   └── main.py
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── README.md
```

---

# Setup

## Start Containers

```bash
docker compose up -d
```

Services:

| Service | Port |
|---|---|
| FastAPI | 8000 |
| Redis | 6379 |
| Redis UI | 8001 |
| Ollama | 11434 |

---

## Install Ollama Models

Enter Ollama container:

```bash
docker exec -it rtfm-ollama bash
```

Install embedding model:

```bash
ollama pull nomic-embed-text
```

Install chat model:

```bash
ollama pull llama3.1
```

Exit:

```bash
exit
```

---

## Add Documents

Create:

```
docs/
```

Example:

```
docs/
 └── manual.txt
```

---

## Run Ingestion

```bash
docker compose exec app python app/ingest.py
```

Expected:

```
Ingestion complete
```

---

## Test API

Request:

```bash
curl -X POST http://localhost:8000/chat \
-H "Content-Type: application/json" \
-d '{"question":"What is this document about?"}'
```

Example response:

```json
{
  "answer": "The document explains..."
}
```

---

## Debugging

Application logs:

```bash
docker compose logs -f app
```

Redis logs:

```bash
docker compose logs -f redis
```

Ollama logs:

```bash
docker compose logs -f ollama
```

Check Redis indexes:

```bash
docker compose exec redis redis-cli FT._LIST
```

---

## Future Improvements

- Automatic startup ingestion
- Automatic Redis index creation
- Streaming responses
- Web interface
- Conversation memory
- Multiple knowledge bases
- Authentication
- Agent tools

---

## License

MIT License
