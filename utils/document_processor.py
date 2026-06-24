"""Process uploaded PDF end-to-end."""

import json
import os
import uuid

from utils.ocr import pdf_to_text, get_page_count
from utils.chunking import split_text
from utils.faiss_store import build_faiss_index
from utils.classifier import classify_document
from utils.metadata_extractor import extract_metadata
from utils.summarizer import make_summary
from utils.analytics import build_analytics

UPLOAD_FOLDER = "uploads"
DATA_FOLDER = "data"


def ensure_folders():
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(DATA_FOLDER, exist_ok=True)


def save_upload_file(file_bytes: bytes, filename: str) -> tuple[str, str]:
    """Save PDF and return (doc_id, pdf_path)."""
    ensure_folders()
    doc_id = str(uuid.uuid4())[:8]
    safe_name = filename.replace(" ", "_")
    pdf_path = os.path.join(UPLOAD_FOLDER, f"{doc_id}_{safe_name}")
    with open(pdf_path, "wb") as f:
        f.write(file_bytes)
    return doc_id, pdf_path


def save_document_data(doc_id: str, data: dict):
    """Save processed document info as JSON."""
    ensure_folders()
    path = os.path.join(DATA_FOLDER, f"{doc_id}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def load_document_data(doc_id: str) -> dict:
    """Load processed document info from JSON."""
    path = os.path.join(DATA_FOLDER, f"{doc_id}.json")
    if not os.path.exists(path):
        raise FileNotFoundError(f"Document {doc_id} not found")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def process_document(doc_id: str, pdf_path: str, filename: str) -> dict:
    """
    Full pipeline: OCR -> classify -> metadata -> analytics -> summary -> FAISS.
    Returns all processed data as a dict.
    """
    page_count = get_page_count(pdf_path)
    text = pdf_to_text(pdf_path)
    chunks = split_text(text)

    classification = classify_document(text)
    metadata = extract_metadata(text, classification["category"])
    analytics = build_analytics(text, page_count)
    summary = make_summary(text)

    build_faiss_index(doc_id, chunks)

    doc_data = {
        "doc_id": doc_id,
        "filename": filename,
        "pdf_path": pdf_path,
        "text_preview": text[:500],
        "classification": classification,
        "metadata": metadata,
        "analytics": analytics,
        "summary": summary,
        "chunk_count": len(chunks),
    }

    save_document_data(doc_id, doc_data)
    return doc_data
