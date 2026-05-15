from rank_bm25 import BM25Okapi

bm25 = None
tokenized_chunks = None
original_chunks = None

def initialize_bm25(chunks):

    global bm25
    global tokenized_chunks
    global original_chunks

    original_chunks = chunks

    tokenized_chunks = [
        chunk.split()
        for chunk in chunks
    ]

    bm25 = BM25Okapi(tokenized_chunks)

def bm25_search(query, top_k=3):

    tokenized_query = query.split()

    scores = bm25.get_scores(tokenized_query)

    ranked_indices = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )[:top_k]

    results = [
        original_chunks[i]
        for i in ranked_indices
    ]

    return results