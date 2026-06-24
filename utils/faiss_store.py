"""FAISS vector store: build, save, load, and search."""

import os
from langchain_community.vectorstores import FAISS
from utils.embeddings import get_embeddings


INDEX_FOLDER = "faiss_index"


def get_index_path(doc_id: str) -> str:
    """Folder path where FAISS files for one document are stored."""
    os.makedirs(INDEX_FOLDER, exist_ok=True)
    return os.path.join(INDEX_FOLDER, doc_id)


def build_faiss_index(doc_id: str, chunks: list[str]):
    """Create FAISS index from text chunks and save to disk."""
    embeddings = get_embeddings()
    vectorstore = FAISS.from_texts(texts=chunks, embedding=embeddings)
    save_path = get_index_path(doc_id)
    vectorstore.save_local(save_path)
    return vectorstore


def load_faiss_index(doc_id: str):
    """Load existing FAISS index from disk."""
    save_path = get_index_path(doc_id)
    embeddings = get_embeddings()
    return FAISS.load_local(
        folder_path=save_path,
        embeddings=embeddings,
        allow_dangerous_deserialization=True,
    )


def index_exists(doc_id: str) -> bool:
    """Check if FAISS index files exist for this document."""
    save_path = get_index_path(doc_id)
    index_file = os.path.join(save_path, "index.faiss")
    store_file = os.path.join(save_path, "index.pkl")
    return os.path.exists(index_file) and os.path.exists(store_file)


def semantic_search(doc_id: str, query: str, top_k: int = 5) -> list[dict]:
    """Return top matching chunks with similarity scores."""
    vectorstore = load_faiss_index(doc_id)
    results = vectorstore.similarity_search_with_score(query, k=top_k)
    output = []
    for doc, score in results:
        output.append({"text": doc.page_content, "score": float(score)})
    return output


def get_retriever(doc_id: str, k: int = 5):
    """Return a LangChain retriever for RAG chat."""
    vectorstore = load_faiss_index(doc_id)
    return vectorstore.as_retriever(search_kwargs={"k": k})
