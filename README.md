# NSCLC Treatment AI Assistant

RAG (Retrieval-Augmented Generation) assistant for NSCLC (Non-Small Cell Lung Cancer) clinical and regulatory oncology documents.

Built with:

* FastAPI
* LangChain
* ChromaDB
* HuggingFace embeddings
* Ollama local LLMs
* SQLite logging
* Docker

---

# Overview

This project implements an end-to-end RAG pipeline capable of answering questions about NSCLC treatment guidelines and regulatory drug information using real oncology documents.

The system:

1. Ingests oncology PDFs
2. Splits documents into chunks
3. Generates embeddings
4. Stores vectors in ChromaDB
5. Retrieves semantically relevant chunks
6. Uses a local LLM (Ollama) to generate grounded answers
7. Returns source attribution and retrieval metadata

---

# Features

* Semantic search over oncology PDFs
* Retrieval-Augmented Generation (RAG)
* Local LLM inference with Ollama
* Source attribution with page references
* FastAPI backend
* Swagger/OpenAPI documentation
* SQLite query logging
* Dockerized deployment
* Health monitoring endpoint

---

# Tech Stack

| Component           | Technology                             |
| ------------------- | -------------------------------------- |
| API                 | FastAPI                                |
| Vector Database     | ChromaDB                               |
| Embeddings          | sentence-transformers/all-MiniLM-L6-v2 |
| LLM                 | Ollama + llama3.2:3b                   |
| Retrieval Framework | LangChain                              |
| Database Logging    | SQLite                                 |
| Containerization    | Docker                                 |

---

# Project Structure

```txt
healthcare-rag-assistant/
│
├── app/
│   ├── main.py
│   ├── ingest.py
│   └── logger.py
│
├── data/
│   ├── oncology_pdfs...
│
├── db/
│   └── query_logs.db
│
├── vector_db/
│
├── Dockerfile
├── requirements.txt
├── .dockerignore
└── README.md
```

---

# Documents Used

The project currently uses:

* ESMO NSCLC Guidelines
* EMA drug regulatory documents
* NSCLC treatment protocols
* Oncology adverse effect information

Example documents:

* Oncogene-Addicted Metastatic NSCLC
* Tagrisso EPAR
* Tecentriq EPAR

---

# Example Questions

```txt
What does the ESMO guideline recommend for EGFR-mutated metastatic NSCLC?
```

```txt
What pulmonary adverse reactions are mentioned across the documents?
```

```txt
Which treatments require EGFR mutation testing?
```

---

# Example Response

```json
{
  "question": "What does the ESMO guideline recommend for EGFR-mutated metastatic NSCLC?",
  "answer": "The ESMO guideline recommends first-line EGFR TKIs for patients with sensitising EGFR mutations. Osimertinib is considered the preferred first-line treatment option for classical activating EGFR mutations.",
  "sources": [
    {
      "source": "data/Oncogene-Addicted Metastatic NSCLC.pdf",
      "page": 12
    }
  ],
  "retrieved_chunks": 5,
  "model": "llama3.2:3b"
}
```

---

# Installation

## Clone repository

```bash
git clone <repo_url>
cd healthcare-rag-assistant
```

---

## Create virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Ollama Setup

Install Ollama:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Download model:

```bash
ollama pull llama3.2:3b
```

Run Ollama:

```bash
OLLAMA_HOST=0.0.0.0:11434 ollama serve
```

---

# Ingest Documents

Place PDFs inside:

```txt
data/
```

Then run:

```bash
python app/ingest.py
```

This creates:

* embeddings
* vector chunks
* Chroma vector database

---

# Run Locally

```bash
uvicorn app.main:app --reload
```

Swagger docs:

```txt
http://127.0.0.1:8000/docs
```

---

# Docker Deployment

## Build image

```bash
sudo docker build -t nsclc-rag-assistant .
```

## Run container

```bash
sudo docker run \
  -p 8000:8000 \
  --add-host=host.docker.internal:host-gateway \
  nsclc-rag-assistant
```

---

# API Endpoints

## Root

```txt
GET /
```

Returns API status.

---

## Health Check

```txt
GET /health
```

Returns:

```json
{
  "status": "ok"
}
```

---

## Ask Question

```txt
POST /ask
```

Request:

```json
{
  "question": "What treatments require EGFR mutation testing?"
}
```

---

# Query Logging

All requests are logged into SQLite:

```txt
db/query_logs.db
```

Stored metadata:

* question
* answer
* retrieved chunks
* model used
* sources
* timestamp

---

# Notes

* This project is intended for educational and AI engineering portfolio purposes.
* Responses are generated only from retrieved document context.
* The assistant does not provide medical advice.

---

# Future Improvements

* Authentication
* Frontend UI
* PostgreSQL logging
* Streaming responses
* Reranking
* Hybrid retrieval
* Cloud deployment

---

# Author

Lucia Navarro Perez
