"""HuggingFace embedding model wrapper."""

from langchain_huggingface import HuggingFaceEmbeddings

EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def get_embeddings():
    """Load and return the embedding model (cached after first call)."""
    return HuggingFaceEmbeddings(model_name=EMBED_MODEL)
