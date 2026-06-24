"""Document metadata endpoints."""

from fastapi import APIRouter, HTTPException

from utils.document_processor import load_document_data

router = APIRouter()


@router.get("/metadata/{doc_id}")
def get_metadata(doc_id: str):
    try:
        data = load_document_data(doc_id)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")

    return {
        "doc_id": doc_id,
        "filename": data.get("filename"),
        "classification": data.get("classification", {}),
        "metadata": data.get("metadata", {}),
    }
