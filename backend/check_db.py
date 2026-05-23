import chromadb

# Load persistent database
client = chromadb.PersistentClient(path="./chroma_db")

# List collections
collections = client.list_collections()

print("\nCollections:\n")

for col in collections:
    print(col.name)

    collection = client.get_collection(col.name)

    data = collection.get()

    print("\nDocuments:\n")
    for i, doc in enumerate(data["documents"]):
        print(f"{i+1}. {doc[:300]}")
        print("-" * 50)

    print("\nMetadata:\n")
    print(data["metadatas"])

    print("\nIDs:\n")
    print(data["ids"])