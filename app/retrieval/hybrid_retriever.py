def hybrid_search(vector_results, bm25_results):

    combined_results = []

    # Add vector search results
    for doc in vector_results["documents"][0]:
        combined_results.append(doc)

    # Add BM25 results
    for doc in bm25_results:
        combined_results.append(doc)

    # Remove duplicates
    unique_results = list(dict.fromkeys(combined_results))

    return unique_results