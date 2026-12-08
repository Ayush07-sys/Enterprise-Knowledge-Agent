
import json
from pathlib import Path

import pymupdf


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"

manifest_path = RAW_DIR / "document_manifest.json"

with open(manifest_path, "r", encoding="utf-8") as file:
    documents = json.load(file)

errors = []
total_characters = 0

for document in documents:
    pdf_path = (
        RAW_DIR
        / document["folder"]
        / f"{document['filename']}.pdf"
    )

    if not pdf_path.exists():
        errors.append((document["document_id"], "PDF missing"))
        continue

    with pymupdf.open(pdf_path) as pdf:
        extracted_text = " ".join(
            page.get_text() for page in pdf
        ).strip()

    total_characters += len(extracted_text)

    if len(extracted_text) < 300:
        errors.append(
            (document["document_id"], "Insufficient text")
        )

    print(
        f"{document['document_id']}: "
        f"{len(extracted_text)} characters"
    )

print("\n--- VALIDATION SUMMARY ---")
print("PDFs expected:", len(documents))
print("Total extracted characters:", total_characters)
print("Errors:", errors if errors else "None")

if not errors and len(documents) == 15:
    print("\nSUCCESS: All 15 PDF documents passed validation.")
else:
    print("\nVALIDATION FAILED: Please investigate the errors.")
