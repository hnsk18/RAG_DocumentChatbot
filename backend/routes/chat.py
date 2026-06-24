"""Question answering (RAG chat) endpoints."""

from fastapi import APIRouter, HTTPException

from models.schemas import ChatRequest, ChatResponse
from utils.document_processor import load_document_data
from utils.faiss_store import get_retriever, index_exists
from utils.llm import answer_question

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat_with_document(body: ChatRequest):
    if not index_exists(body.doc_id):
        raise HTTPException(status_code=404, detail="Document index not found")

    try:
        load_document_data(body.doc_id)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Document not found")

    retriever = get_retriever(body.doc_id, k=5)
    docs = retriever.invoke(body.question)
    context = "\n\n".join(d.page_content for d in docs)
    sources = [d.page_content[:200] for d in docs]

    answer = answer_question(context, body.question)

    return ChatResponse(answer=answer, sources=sources)
