from fastapi import UploadFile, File
import shutil
import os
from fastapi import FastAPI
from pydantic import BaseModel

from app.ingestion.pdf_loader import load_pdf
from app.ingestion.chunker import chunk_text

from app.retrieval.embedder import (
    create_embeddings,
    embed_query
)

from app.retrieval.vector_store import (
    store_chunks,
    query_chunks
)

from app.retrieval.bm25_retriever import (
    initialize_bm25,
    bm25_search
)

from app.retrieval.hybrid_retriever import hybrid_search
from app.retrieval.reranker import rerank

from app.generation.generator import generate_answer

app = FastAPI()

# Load and initialize system ONCE
text = load_pdf("data/documents/sample.pdf")

chunks = chunk_text(text)

initialize_bm25(chunks)

embeddings = create_embeddings(chunks)

store_chunks(
    chunks,
    embeddings,
    "sample.pdf"
)

class QueryRequest(BaseModel):
    question: str

@app.post("/ask")
def ask_question(request: QueryRequest):

    query = request.question

    # BM25 retrieval
    bm25_results = bm25_search(query)

    # Embedding retrieval
    query_embedding = embed_query(query)

    results = query_chunks(query_embedding)

    top_distance = results["distances"][0][0]

    if top_distance > 1.5:
        return {
            "answer": "I could not find relevant information in the documents.",
            "sources": []
        }

    # Hybrid retrieval
    retrieved_chunks = hybrid_search(
        results,
        bm25_results
    )

    # Rerank
    retrieved_chunks = rerank(
        query,
        retrieved_chunks
    )

    # Generate answer
    answer = generate_answer(
        query,
        retrieved_chunks
    )

    sources = results["metadatas"][0]

    return {
        "question": query,
        "answer": answer,
        "sources": sources
    }

@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):

    # Save uploaded file
    os.makedirs("data/uploads", exist_ok=True)
    file_path = f"data/uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Process uploaded PDF
    text = load_pdf(file_path)

    chunks = chunk_text(text)

    initialize_bm25(chunks)

    embeddings = create_embeddings(chunks)

    store_chunks(
    chunks,
    embeddings,
    file.filename
)

    return {
        "message": f"{file.filename} uploaded successfully!",
        "chunks_created": len(chunks)
    }