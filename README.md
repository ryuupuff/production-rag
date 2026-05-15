# Production-Grade RAG System

## Overview

This project is a production-oriented Retrieval Augmented Generation (RAG) system built from scratch using modern retrieval and AI engineering practices.

Unlike basic “chat with PDF” applications, this system focuses on:

- Grounded generation
- Hybrid retrieval
- Retrieval precision
- Citation-aware responses
- Hallucination prevention
- Dynamic document ingestion
- API-first architecture

The system supports dynamic PDF uploads, semantic search, keyword search, reranking, and grounded answer generation through a FastAPI backend.

---

# Features

- PDF ingestion pipeline
- Dynamic document uploads
- Automatic text extraction using PyMuPDF
- Semantic chunking pipeline
- Embedding generation using Sentence Transformers
- Vector storage using ChromaDB
- BM25 keyword retrieval
- Hybrid retrieval architecture
- Cross-encoder reranking
- Retrieval confidence guardrails
- Citation-aware responses
- FastAPI backend
- Swagger/OpenAPI documentation
- REST API endpoints for querying and uploading documents
- Multi-document retrieval support

---

# System Architecture

## Retrieval Pipeline

```text
PDF Upload
    ↓
Text Extraction
    ↓
Chunking
    ↓
Embedding Generation
    ↓
Vector Storage
    ↓
BM25 Retrieval + Semantic Retrieval
    ↓
Hybrid Retrieval Merge
    ↓
Cross-Encoder Reranking
    ↓
Grounded LLM Generation
    ↓
Citation-Aware Response
```

---

# Tech Stack

## Backend

- Python
- FastAPI
- Uvicorn

## Retrieval and AI

- Sentence Transformers
- ChromaDB
- BM25 (rank-bm25)
- Cross-Encoder Reranking
- OpenAI-compatible inference API

## Document Processing

- PyMuPDF (fitz)

## API and Validation

- Pydantic

---

# Retrieval Architecture

## Semantic Retrieval

Dense vector retrieval is implemented using Sentence Transformer embeddings and ChromaDB.

The system converts:

- Document chunks → embedding vectors
- User queries → embedding vectors

Similarity search retrieves semantically relevant chunks even when exact wording differs.

---

## BM25 Keyword Retrieval

Traditional BM25 retrieval is implemented to improve:

- Exact term matching
- Acronym retrieval
- Technical keyword matching
- Identifier retrieval

This complements dense vector search.

---

## Hybrid Retrieval

The system combines:

- Dense semantic retrieval
- BM25 lexical retrieval

Hybrid retrieval improves:

- Recall
- Robustness
- Coverage
- Retrieval reliability

---

## Cross-Encoder Reranking

Retrieved chunks are reranked using a cross-encoder model.

This improves:

- Precision
- Relevance scoring
- Context quality
- Final answer grounding

The reranker filters noisy retrieval candidates before generation.

---

## Hallucination Prevention

The system includes retrieval confidence thresholds.

If retrieval confidence falls below the threshold:

- The model refuses to answer
- Unsupported generations are prevented

This enforces grounded generation behavior.

---

# API Endpoints

## Upload PDF

```http
POST /upload
```

Uploads and ingests a PDF dynamically.

### Functionality

- Saves uploaded file
- Extracts text
- Chunks document
- Creates embeddings
- Updates retrieval systems
- Stores metadata

---

## Ask Questions

```http
POST /ask
```

Queries the retrieval system and returns grounded answers.

### Example Request

```json
{
  "question": "What is self-attention?"
}
```

### Example Response

```json
{
  "question": "What is self-attention?",
  "answer": "Self-attention relates different positions of a sequence to compute representations.",
  "sources": [
    {
      "source": "attention_paper.pdf",
      "chunk_id": 2
    }
  ]
}
```

---

# Project Structure

```text
production-rag/
│
├── app/
│   ├── api/
│   │   └── routes.py
│   │
│   ├── generation/
│   │   └── generator.py
│   │
│   ├── ingestion/
│   │   ├── chunker.py
│   │   └── pdf_loader.py
│   │
│   └── retrieval/
│       ├── bm25_retriever.py
│       ├── embedder.py
│       ├── hybrid_retriever.py
│       ├── reranker.py
│       └── vector_store.py
│
├── data/
│   ├── documents/
│   └── uploads/
│
├── evaluation/
│
├── main.py
├── requirements.txt
└── README.md
```

---

# Running the Project

## Clone Repository

```bash
git clone https://github.com/your-username/production-rag.git
cd production-rag
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a `.env` file:

```env
GITHUB_TOKEN=YOUR_TOKEN
```

---

## Start FastAPI Server

```bash
uvicorn app.api.routes:app --reload
```

---

## Open Swagger Docs

```text
http://127.0.0.1:8000/docs
```

---

# Future Improvements

- Persistent vector database storage
- User authentication
- Multi-user workspaces
- Metadata filtering
- Conversational memory
- Streaming responses
- Docker deployment
- CI/CD pipelines
- RAG evaluation with Ragas
- Advanced reranking strategies
- Query expansion
- Reciprocal rank fusion
- Frontend interface using React or Next.js

---

# Key Engineering Concepts Demonstrated

- Retrieval Augmented Generation (RAG)
- Hybrid retrieval systems
- Dense vector search
- BM25 lexical retrieval
- Cross-encoder reranking
- Grounded generation
- Hallucination mitigation
- Metadata-aware retrieval
- Dynamic document ingestion
- REST API design
- AI backend engineering
- Retrieval pipeline optimization

---

# License

This project is intended for educational and portfolio purposes.
