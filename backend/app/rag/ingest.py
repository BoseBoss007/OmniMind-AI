import chromadb

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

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
chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)


# -----------------------------------
# Ingest PDF
# -----------------------------------
def ingest_pdf(pdf_path: str, pdf_name: str):

    print(f"\nProcessing PDF: {pdf_name}")

    # -----------------------------------
    # DELETE OLD COLLECTION
    # -----------------------------------
    try:

        chroma_client.delete_collection(
            name="pdf_documents"
        )

        print("Old collection deleted.")

    except:

        print("No old collection found.")

    # -----------------------------------
    # CREATE NEW COLLECTION
    # -----------------------------------
    collection = chroma_client.get_or_create_collection(
        name="pdf_documents"
    )

    # -----------------------------------
    # LOAD PDF
    # -----------------------------------
    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    # -----------------------------------
    # SPLIT DOCUMENTS
    # -----------------------------------
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(
        documents
    )

    print(f"Total chunks created: {len(chunks)}")

    # -----------------------------------
    # PREPARE DATA
    # -----------------------------------
    texts = []

    metadatas = []

    ids = []

    for i, chunk in enumerate(chunks):

        texts.append(
            chunk.page_content
        )

        metadatas.append({
            "pdf_name": pdf_name,
            "chunk_id": i
        })

        ids.append(str(i))

    # -----------------------------------
    # CREATE EMBEDDINGS
    # -----------------------------------
    embeddings = embedding_model.encode(
        texts
    )

    # -----------------------------------
    # STORE IN CHROMADB
    # -----------------------------------
    collection.add(
        documents=texts,
        embeddings=embeddings.tolist(),
        metadatas=metadatas,
        ids=ids
    )

    print("Documents stored successfully")

    return "PDF stored successfully"