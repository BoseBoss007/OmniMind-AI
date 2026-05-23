import chromadb

from sentence_transformers import SentenceTransformer


# -----------------------------------
# Embedding model
# -----------------------------------
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# -----------------------------------
# ChromaDB client
# -----------------------------------
client = chromadb.PersistentClient(
    path="./chroma_db"
)


# -----------------------------------
# Retrieve chunks
# -----------------------------------
def retrieve_chunks(query: str, top_k=15):

    # Get collection
    collection = client.get_or_create_collection(
        name="pdf_documents"
    )

    # Query embedding
    query_embedding = embedding_model.encode(
        query
    )

    # Query database
    results = collection.query(
        query_embeddings=[
            query_embedding.tolist()
        ],
        n_results=top_k
    )

    documents = results["documents"][0]

    distances = results["distances"][0]

    # Debugging
    print("\nRetrieved Chunks:\n")

    for i in range(len(documents)):

        print(f"\nChunk {i+1}")
        print(f"Distance: {distances[i]}")
        print(documents[i][:500])

    return documents