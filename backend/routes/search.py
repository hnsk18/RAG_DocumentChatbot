"""Semantic chunk search endpoints."""

from fastapi import APIRouter, HTTPException

from models.schemas import SearchRequest, SearchResponse
from utils.document_processor import load_document_data
from utils.faiss_store import semantic_search, index_exists

router = APIRouter()


@router.post("/search", response_model=SearchResponse)
def search_document(body: SearchRequest):
    if not index_exists(body.doc_id):
        raise HTTPException(status_code=404, detail="Document index not found")

    try:
        load_document_data(body.doc_id)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")

    results = semantic_search(body.doc_id, body.query, top_k=body.top_k)
    return SearchResponse(results=results)
