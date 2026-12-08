
import json
from pathlib import Path

from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma


# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

CHUNKS_PATH = BASE_DIR / "data" / "processed" / "knowledge_chunks.jsonl"
CHROMA_PATH = BASE_DIR / "vector_store"

COLLECTION_NAME = "northstar_knowledge"
EMBEDDING_MODEL = "nomic-embed-text"
OLLAMA_BASE_URL = "http://localhost:11434"


# --------------------------------------------------
# 2. LOAD KNOWLEDGE CHUNKS
# --------------------------------------------------

def load_chunks():

    documents = []
    chunk_ids = []

    with open(CHUNKS_PATH, "r", encoding="utf-8") as file:

        for line in file:

            record = json.loads(line)

            document = Document(
                page_content=record["text"],
                metadata=record["metadata"]
            )

            documents.append(document)
            chunk_ids.append(record["metadata"]["chunk_id"])

    return documents, chunk_ids


# --------------------------------------------------
# 3. INITIALIZE EMBEDDING MODEL
# --------------------------------------------------

def initialize_embeddings():

    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL
    )

    return embeddings


# --------------------------------------------------
# 4. BUILD CHROMADB VECTOR STORE
# --------------------------------------------------

def build_vector_store(documents, chunk_ids, embeddings):

    CHROMA_PATH.mkdir(parents=True, exist_ok=True)

    # Open an existing collection so it can be safely rebuilt.
    existing_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_PATH)
    )

    # Remove previous collection to prevent duplicate records.
    existing_store.delete_collection()

    # Create a fresh collection.
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=str(CHROMA_PATH)
    )

    # Generate embeddings and insert documents.
    vector_store.add_documents(
        documents=documents,
        ids=chunk_ids
    )

    return vector_store


# --------------------------------------------------
# 5. VALIDATE VECTOR STORE
# --------------------------------------------------

def validate_vector_store(vector_store):

    total_vectors = vector_store._collection.count()

    print("\n--- VECTOR STORE VALIDATION ---")
    print("Collection:", COLLECTION_NAME)
    print("Stored vectors:", total_vectors)

    if total_vectors != 41:
        raise RuntimeError(
            f"Expected 41 vectors, but found {total_vectors}."
        )

    print("Validation: PASSED")


# --------------------------------------------------
# 6. TEST SEMANTIC RETRIEVAL
# --------------------------------------------------

def test_retrieval(vector_store):

    test_queries = [
        "How many annual leave days do employees receive?",
        "What is the SLA for critical customer support cases?",
        "What approval is required for purchases above $5,000?"
    ]

    print("\n--- SEMANTIC RETRIEVAL TESTS ---")

    for query in test_queries:

        print(f"\nQuery: {query}")

        results = vector_store.similarity_search(
            query,
            k=3
        )

        for rank, document in enumerate(results, start=1):

            print(f"\nResult {rank}")
            print("Document:", document.metadata["document_id"])
            print("Title:", document.metadata["title"])
            print("Page:", document.metadata["page_number"])
            print("Content:", document.page_content[:250])


# --------------------------------------------------
# 7. MAIN EXECUTION
# --------------------------------------------------

def main():

    print("\nStarting Northstar vector store construction...")

    print("\nLoading knowledge chunks...")
    documents, chunk_ids = load_chunks()

    print("Chunks loaded:", len(documents))

    if not documents:
        raise RuntimeError("No knowledge chunks found.")

    if len(chunk_ids) != len(set(chunk_ids)):
        raise RuntimeError("Duplicate chunk IDs detected.")

    print("\nInitializing embedding model...")
    embeddings = initialize_embeddings()

    print("Embedding model:", EMBEDDING_MODEL)

    print("\nBuilding ChromaDB vector store...")
    vector_store = build_vector_store(
        documents,
        chunk_ids,
        embeddings
    )

    validate_vector_store(vector_store)

    test_retrieval(vector_store)

    print("\nSUCCESS: Vector store created and retrieval tested.")
    print("Storage location:", CHROMA_PATH)


if __name__ == "__main__":
    main()
