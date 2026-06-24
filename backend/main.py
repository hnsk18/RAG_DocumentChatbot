"""FastAPI backend for AI Document Intelligence System."""

import sys
from pathlib import Path

# Allow imports from project root (utils/, models/)
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.routes import upload, summary, metadata, analytics, chat, search

app = FastAPI(
    title="AI Document Intelligence API",
    description="Upload PDFs, extract metadata, summarize, search, and chat.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router, prefix="/api", tags=["Upload"])
app.include_router(summary.router, prefix="/api", tags=["Summary"])
app.include_router(metadata.router, prefix="/api", tags=["Metadata"])
app.include_router(analytics.router, prefix="/api", tags=["Analytics"])
app.include_router(chat.router, prefix="/api", tags=["Chat"])
app.include_router(search.router, prefix="/api", tags=["Search"])


@app.get("/")
def root():
    return {"message": "AI Document Intelligence API is running"}
