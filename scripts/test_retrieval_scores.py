
from pathlib import Path

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings


BASE_DIR = Path(__file__).resolve().parent.parent

CHROMA_PATH = BASE_DIR / "vector_store"

embeddings = OllamaEmbeddings(
    model="nomic-embed-text",
    base_url="http://localhost:11434"
)

vector_store = Chroma(
    collection_name="northstar_knowledge",
    embedding_function=embeddings,
    persist_directory=str(CHROMA_PATH)
)


test_questions = [
    "How many annual leave days do employees receive?",
    "What is the SLA for critical customer support cases?",
    "What approval is required for purchases above $5,000?",
    "What is Northstar's employee maternity leave policy?",
    "What is the weather forecast for Chennai?",
]


for question in test_questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)

    results = vector_store.similarity_search_with_relevance_scores(
        question,
        k=3
    )

    for rank, (document, score) in enumerate(results, start=1):

        print(f"\nResult {rank}")
        print("Document:", document.metadata["document_id"])
        print("Title:", document.metadata["title"])
        print("Relevance score:", round(score, 4))
        print("Content:", document.page_content[:180])
