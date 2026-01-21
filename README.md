
# Document RAG System (Agentic QA)

## Overview
This project implements a document-based Retrieval-Augmented Generation (RAG) system. 
It ingests PDF documents, stores extracted content in a vector database, and answers user queries using an agent-based LLM pipeline.
The system is containerized using Docker and exposes a FastAPI interface.

---

## Features
- PDF ingestion (text and tables)
- Vector storage using Weaviate
- Agent-based question answering
- Local LLM inference (Ollama)
- Dockerized deployment
- Basic evaluation pipeline

---

## Project Structure
```
doc-rag-system/
│
├── app/
│   ├── main.py              # FastAPI entry point
│   ├── agent.py             # Agent logic for answering questions
│   ├── retriever.py         # Retriever (Docker-based)
│   ├── retriever_local.py   # Retriever for local evaluation
│   └── ingest_multimodal.py # PDF ingestion script
│
├── data/
│   └── nature21056.pdf      # Sample document
│
├── docker/
│   ├── docker-compose.yml
│   └── Dockerfile
│
├── evaluation/
│   ├── evaluate_task2.py    # Custom evaluation for Task 2
│   └── run_ragas_eval.py    # (Optional) RAGAS-based evaluation
│
├── requirements.txt
├── README.md
└── project_report.pdf
```

---

## System Architecture
1. Documents are ingested and chunked
2. Chunks are stored in Weaviate with metadata
3. User queries are sent to FastAPI
4. Relevant contexts are retrieved from Weaviate
5. Agent constructs a prompt using retrieved context
6. LLM generates a grounded answer

---

## Setup Instructions

### Prerequisites
- Docker & Docker Compose
- Python 3.10+
- Ollama installed locally

### Run with Docker
```
docker compose -f docker/docker-compose.yml up --build
```

Access API:
- http://localhost:8000/docs

---

## Ingest Document
```
docker exec -it rag-api python app/ingest_multimodal.py
```

---

## Query the System
Use the `/query` endpoint via Swagger UI.

---

## Evaluation (Task 2)
Run custom evaluation:
```
python -m evaluation.evaluate_task2
```

Metrics:
- Retrieval Precision
- Contextual Accuracy

---

## Challenges Faced
- Weaviate client version incompatibilities
- Docker networking configuration
- Vectorizer limitations in Weaviate
- Evaluation framework stability issues

---

## Final Notes
This repository demonstrates a complete end-to-end RAG system with ingestion, retrieval, reasoning, and evaluation.
