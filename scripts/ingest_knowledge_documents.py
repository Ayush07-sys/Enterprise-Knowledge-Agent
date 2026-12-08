
import json
from pathlib import Path

import pymupdf
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

MANIFEST_PATH = RAW_DIR / "document_manifest.json"
OUTPUT_PATH = PROCESSED_DIR / "knowledge_chunks.jsonl"

CHUNK_SIZE = 900
CHUNK_OVERLAP = 150


def load_manifest():
    with open(MANIFEST_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def extract_pdf_pages(pdf_path):
    pages = []

    with pymupdf.open(pdf_path) as pdf:
        for page_number, page in enumerate(pdf, start=1):
            text = page.get_text().strip()

            if text:
                pages.append({
                    "page_number": page_number,
                    "text": text
                })

    return pages


def create_chunks(document_metadata, pdf_path, splitter):
    pages = extract_pdf_pages(pdf_path)
    chunks = []

    for page in pages:
        page_document = Document(
            page_content=page["text"],
            metadata={
                "document_id": document_metadata["document_id"],
                "title": document_metadata["title"],
                "department": document_metadata["department"],
                "category": document_metadata["category"],
                "version": document_metadata["version"],
                "effective_date": document_metadata["effective_date"],
                "page_number": page["page_number"],
                "source": str(pdf_path.relative_to(BASE_DIR)),
                "source_format": "pdf"
            }
        )

        page_chunks = splitter.split_documents([page_document])

        for chunk in page_chunks:
            chunks.append({
                "text": chunk.page_content,
                "metadata": chunk.metadata
            })

    return chunks


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    manifest = load_manifest()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        add_start_index=True
    )

    all_chunks = []
    document_errors = []

    print("\nStarting document ingestion...\n")

    for document in manifest:
        pdf_path = (
            RAW_DIR
            / document["folder"]
            / f"{document['filename']}.pdf"
        )

        if not pdf_path.exists():
            document_errors.append(
                f"{document['document_id']}: PDF missing"
            )
            continue

        chunks = create_chunks(document, pdf_path, splitter)

        for index, chunk in enumerate(chunks, start=1):
            chunk["metadata"]["chunk_id"] = (
                f"{document['document_id']}-CH{index:03d}"
            )

        all_chunks.extend(chunks)

        print(
            f"{document['document_id']}: "
            f"{len(chunks)} chunks"
        )

    with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
        for chunk in all_chunks:
            file.write(
                json.dumps(chunk, ensure_ascii=False) + "\n"
            )

    print("\n--- INGESTION SUMMARY ---")
    print("Documents in manifest:", len(manifest))
    print("Documents processed:", len(manifest) - len(document_errors))
    print("Total chunks created:", len(all_chunks))
    print("Output:", OUTPUT_PATH.relative_to(BASE_DIR))
    print("Errors:", document_errors if document_errors else "None")

    if document_errors or not all_chunks:
        raise RuntimeError("Document ingestion did not complete successfully.")

    print("\nSUCCESS: Document extraction and chunking completed.")


if __name__ == "__main__":
    main()
