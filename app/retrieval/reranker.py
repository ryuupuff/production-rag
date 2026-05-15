from sentence_transformers import CrossEncoder

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)

def rerank(query, retrieved_chunks, top_k=3):

    pairs = [
        (query, chunk)
        for chunk in retrieved_chunks
    ]

    scores = reranker.predict(pairs)

    ranked_results = sorted(
        zip(retrieved_chunks, scores),
        key=lambda x: x[1],
        reverse=True
    )

    top_results = ranked_results[:top_k]

    reranked_chunks = [
        result[0]
        for result in top_results
    ]

    return reranked_chunks