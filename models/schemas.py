"""Pydantic schemas for API request/response models."""

from pydantic import BaseModel
from typing import Optional


class UploadResponse(BaseModel):
    doc_id: str
    filename: str
    message: str


class ChatRequest(BaseModel):
    doc_id: str
    question: str


class ChatResponse(BaseModel):
    answer: str
    sources: list[str]


class SearchRequest(BaseModel):
    doc_id: str
    query: str
    top_k: int = 5


class SearchResponse(BaseModel):
    results: list[dict]


class DocumentInfo(BaseModel):
    doc_id: str
    filename: str
    category: Optional[str] = None
    title: Optional[str] = None
