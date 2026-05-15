import chromadb

client = chromadb.Client()

collection = client.get_or_create_collection(
    name="rag_collection"
)

def store_chunks(chunks, embeddings, source):

    for i, (chunk, embedding) in enumerate(
        zip(chunks, embeddings)
    ):

        collection.add(
            ids=[f"{source}_{i}"],
            documents=[chunk],
            embeddings=[embedding.tolist()],
            metadatas=[{
                "source": source,
                "chunk_id": i
            }]
        )

    print("Chunks stored successfully!")

def query_chunks(query_embedding, n_results=3):

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=n_results
    )

    return results