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

from app.generation.generator import generate_answer

from app.retrieval.bm25_retriever import (
    initialize_bm25,
    bm25_search
)

from app.retrieval.hybrid_retriever import hybrid_search

from app.retrieval.reranker import rerank

# Load PDF
text = load_pdf("data/documents/sample.pdf")

# Chunk
chunks = chunk_text(text)

# Initialize BM25
initialize_bm25(chunks)

# Embed
embeddings = create_embeddings(chunks)

# Store
store_chunks(chunks, embeddings)

# User query
query = "How does the model focus on different parts of a sentence?"

# BM25 keyword search
bm25_results = bm25_search(query)

print("\nBM25 RESULTS:\n")

for result in bm25_results:
    print(result[:500])
    print("\n" + "="*80 + "\n")

# Embed query
query_embedding = embed_query(query)

# Vector retrieval
results = query_chunks(query_embedding)

print("\nDISTANCES:\n")
print(results["distances"])

top_distance = results["distances"][0][0]

# Hallucination guardrail
if top_distance > 1.5:
    print("\nI could not find relevant information in the documents.")
    exit()

# Hybrid retrieval merge
retrieved_chunks = hybrid_search(
    results,
    bm25_results
)

# Rerank retrieved chunks
retrieved_chunks = rerank(
    query,
    retrieved_chunks
)

print("\nRERANKED CHUNKS:\n")

for chunk in retrieved_chunks:
    print(chunk[:500])
    print("\n" + "="*80 + "\n")

# Generate answer
answer = generate_answer(
    query,
    retrieved_chunks
)

print("\nQUESTION:\n")
print(query)

print("\nANSWER:\n")
print(answer)

print("\nSOURCES:\n")

for metadata in results["metadatas"][0]:
    print(
        f"Source: {metadata['source']} | Chunk ID: {metadata['chunk_id']}"
    )