# AI Document Intelligence System

An end-to-end **AI Document Intelligence** web app that uploads PDFs, extracts text (including scanned documents via OCR), classifies documents, extracts metadata, summarizes content, builds a FAISS vector index, and supports semantic search + RAG-based question answering.

Built as a realistic **AI/ML internship project** with a **FastAPI backend** and **React frontend**.

---

## Features

- **PDF Upload & Processing** – upload scanned or text PDFs
- **OCR** – extract text from scanned pages using Tesseract + pdf2image
- **Document Classification** – resume, invoice, research paper, legal doc (rule-based)
- **Metadata Extraction** – title, keywords, category, entities (emails, dates, phones, amounts)
- **Summarization** – LLM summary (Mistral) with extractive fallback
- **Semantic Chunk Search** – FAISS + HuggingFace embeddings
- **Question Answering (RAG)** – retrieve relevant chunks and answer with LLM
- **Basic Analytics** – pages, word count, keyword frequency

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | React, Vite, React Router |
| Backend | FastAPI, Uvicorn |
| AI/ML | LangChain, HuggingFace Embeddings, FAISS |
| OCR | pytesseract, pdf2image, Poppler |
| LLM | Mistral API (optional) |

---

## Architecture

```
React UI  -->  FastAPI API  -->  utils/ (OCR, chunking, FAISS, LLM)
                     |
                     +--> uploads/ (PDF files)
                     +--> data/ (JSON metadata per doc)
                     +--> faiss_index/ (vector indexes)
```

**Flow:** Upload PDF → OCR → classify → metadata → analytics → summary → chunk → embed → FAISS → chat/search

---

## Folder Structure

```
chatbot/
├── backend/
│   ├── main.py                 # FastAPI app entry
│   └── routes/
│       ├── upload.py           # POST /api/upload
│       ├── summary.py          # GET /api/summary/{doc_id}
│       ├── metadata.py         # GET /api/metadata/{doc_id}
│       ├── analytics.py        # GET /api/analytics/{doc_id}
│       ├── chat.py             # POST /api/chat
│       └── search.py           # POST /api/search
├── frontend/
│   ├── src/
│   │   ├── pages/              # Upload, Summary, Metadata, Analytics, Chat
│   │   ├── api.js              # API client
│   │   └── App.jsx
│   └── package.json
├── utils/
│   ├── ocr.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── faiss_store.py
│   ├── classifier.py
│   ├── metadata_extractor.py
│   ├── summarizer.py
│   ├── analytics.py
│   ├── llm.py
│   └── document_processor.py
├── models/
│   └── schemas.py              # Pydantic models
├── docs/
│   └── screenshots.md
├── requirements.txt
├── README.md
└── PROJECT_FLOW.md
```

---

## Installation

### Prerequisites

- Python 3.11+
- Node.js 18+
- **Poppler** (for pdf2image) – add to PATH on Windows
- **Tesseract OCR** – add to PATH on Windows
- (Optional) **Mistral API key** for LLM summary and chat

### Backend

```bash
cd chatbot
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt

set MISTRAL_API_KEY=your_key_here   # optional but recommended

uvicorn backend.main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open: **http://localhost:5173**

---

## Usage

1. Go to **Upload** page and select a PDF
2. Wait for processing (OCR + indexing can take time for scanned PDFs)
3. Visit **Summary**, **Metadata**, **Analytics** pages to view results
4. Use **Chat** page to ask questions or run semantic search

Document ID is stored in browser `localStorage` after upload.

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/upload` | Upload and process PDF |
| GET | `/api/summary/{doc_id}` | Get document summary |
| GET | `/api/metadata/{doc_id}` | Get classification + metadata |
| GET | `/api/analytics/{doc_id}` | Get pages, word count, keywords |
| POST | `/api/chat` | RAG question answering |
| POST | `/api/search` | Semantic chunk search |

### Example: Upload

```bash
curl -X POST "http://127.0.0.1:8000/api/upload" -F "file=@sample.pdf"
```

### Example: Chat

```bash
curl -X POST "http://127.0.0.1:8000/api/chat" \
  -H "Content-Type: application/json" \
  -d "{\"doc_id\": \"abc12345\", \"question\": \"What is this document about?\"}"
```

Interactive API docs: **http://127.0.0.1:8000/docs**

---

## Screenshots

> Place screenshots in `docs/` folder.

| Page | Placeholder |
|------|-------------|
| Upload | `docs/upload.png` |
| Summary | `docs/summary.png` |
| Metadata | `docs/metadata.png` |
| Analytics | `docs/analytics.png` |
| Chat | `docs/chat.png` |

---

## Future Improvements

- Better OCR preprocessing (deskew, denoise)
- ML-based document classifier (TF-IDF + Logistic Regression or fine-tuned BERT)
- NER with spaCy for entity extraction
- User authentication and document history
- PostgreSQL for metadata storage
- Docker deployment
- Streaming chat responses
- Multi-document search across a corpus

---

## Resume Description

> Built an **AI Document Intelligence System** using **FastAPI**, **React**, **LangChain**, **FAISS**, and **HuggingFace embeddings** to process scanned PDFs with **OCR**, perform **document classification**, **metadata extraction**, **summarization**, **semantic search**, and **RAG-based Q&A**. Implemented a modular Python pipeline for chunking, vector indexing, and LLM integration, demonstrating practical NLP and retrieval-augmented generation skills suitable for AI/ML internship roles.

---

## License

Educational / internship project – free to use and modify.
