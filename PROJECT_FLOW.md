# PROJECT_FLOW.md – How This Project Works (Interview Revision Guide)

This document explains the **AI Document Intelligence System** in simple language so you can revise before AI/ML internship interviews.

---

## 1. Big Picture (30-Second Explanation)

> "I built a document intelligence web app. Users upload a PDF. The backend runs OCR if needed, extracts text, classifies the document type, pulls metadata, summarizes it, splits text into chunks, creates embeddings, stores them in FAISS, and then users can ask questions using RAG or search semantically. Frontend is React, backend is FastAPI."

---

## 2. Step-by-Step Flow After PDF Upload

```
User selects PDF (React Upload Page)
        |
        v
POST /api/upload  (FastAPI)
        |
        v
Save PDF in uploads/ folder
        |
        v
OCR (pdf2image + pytesseract)  --> full text
        |
        v
Classify document (keyword rules)
        |
        v
Extract metadata (title, keywords, entities)
        |
        v
Build analytics (pages, word count)
        |
        v
Generate summary (LLM or fallback)
        |
        v
Split text into chunks
        |
        v
Create embeddings (HuggingFace)
        |
        v
Store vectors in FAISS (faiss_index/)
        |
        v
Save all results in data/{doc_id}.json
        |
        v
Return doc_id to frontend (stored in localStorage)
```

After this, other pages use `doc_id` to fetch summary, metadata, analytics, or chat.

---

## 3. Core Concepts Explained Simply

### 3.1 OCR (Optical Character Recognition)

**Problem:** Scanned PDFs are images, not selectable text.

**Solution:**
1. `pdf2image` converts each PDF page into an image (uses Poppler).
2. `pytesseract` runs Tesseract OCR on each image.
3. OCR output text is combined into one string.

**File:** `utils/ocr.py`  
**Functions:** `pdf_to_text()`, `get_page_count()`

---

### 3.2 Text Extraction vs OCR

- **Digital PDF:** text can sometimes be extracted directly (not implemented here – we use OCR for scanned docs).
- **Scanned PDF:** OCR is required.

In this project we treat uploads as scanned-friendly and always run OCR pipeline.

---

### 3.3 Chunking

Long documents cannot be embedded as one vector efficiently.

**Why chunk?**
- Embeddings work better on smaller text pieces.
- Retrieval finds only relevant parts for a question.

**How?**
- `RecursiveCharacterTextSplitter` splits text into ~500 character chunks with 50 overlap.

**File:** `utils/chunking.py`  
**Function:** `split_text()`

---

### 3.4 Embeddings

An **embedding** converts text into a numeric vector (list of numbers).

Similar meaning → vectors close together in vector space.

**Model used:** `sentence-transformers/all-MiniLM-L6-v2` (via LangChain HuggingFace wrapper)

**File:** `utils/embeddings.py`  
**Function:** `get_embeddings()`

---

### 3.5 FAISS Vector Storage

**FAISS** (Facebook AI Similarity Search) stores embeddings and finds nearest neighbors fast.

**Process:**
1. Each chunk → embedding vector
2. Vectors saved in `faiss_index/{doc_id}/`
3. Files: `index.faiss`, `index.pkl`

**File:** `utils/faiss_store.py`  
**Important functions:**
- `build_faiss_index()` – create and save
- `load_faiss_index()` – load existing
- `semantic_search()` – query → top matching chunks
- `get_retriever()` – used for RAG chat

---

### 3.6 Semantic Search

User query is converted to embedding → compared with chunk embeddings → closest chunks returned.

This is **meaning-based** search, not just keyword matching.

Example: query "payment details" may match "total amount due" even if exact words differ.

**API:** `POST /api/search`  
**File:** `backend/routes/search.py`

---

### 3.7 Retrieval (RAG – Retrieval Augmented Generation)

RAG = retrieve relevant context + generate answer with LLM.

**Steps for chat:**
1. User asks question
2. Retriever fetches top-k chunks from FAISS
3. Chunks joined as context
4. LLM prompt: context + question
5. LLM returns answer grounded in context

**API:** `POST /api/chat`  
**Files:** `backend/routes/chat.py`, `utils/llm.py`

---

### 3.8 Summarization

**Primary:** Mistral LLM summarizes first ~4000 chars in bullet points.  
**Fallback:** extractive summary (first few long sentences) if API key missing.

**File:** `utils/summarizer.py`  
**API:** `GET /api/summary/{doc_id}`

---

### 3.9 Metadata Extraction

Extract structured info without ML training:

| Field | Method |
|-------|--------|
| Title | First non-empty line |
| Keywords | Word frequency (stopwords removed) |
| Entities | Regex (emails, dates, phones, amounts) |

**File:** `utils/metadata_extractor.py`

---

### 3.10 Document Classification

Simple **rule-based classifier** using keyword scores:

- resume → "skills", "experience", "education"
- invoice → "invoice", "tax", "payment"
- research_paper → "abstract", "references", "doi"
- legal_doc → "agreement", "contract", "clause"

Highest score wins. If no match → `general`.

**File:** `utils/classifier.py`

---

## 4. File-by-File Guide

### Backend

| File | Why it exists | What it does |
|------|---------------|--------------|
| `backend/main.py` | App entry point | Creates FastAPI app, CORS, registers routes |
| `backend/routes/upload.py` | Upload API | Receives PDF, runs full pipeline |
| `backend/routes/summary.py` | Summary API | Returns stored summary |
| `backend/routes/metadata.py` | Metadata API | Returns classification + metadata |
| `backend/routes/analytics.py` | Analytics API | Returns stats |
| `backend/routes/chat.py` | Chat API | RAG Q&A |
| `backend/routes/search.py` | Search API | Semantic chunk search |

### Utils (Core Logic)

| File | Important functions | Libraries |
|------|---------------------|-----------|
| `utils/document_processor.py` | `process_document()` | orchestrates everything |
| `utils/ocr.py` | `pdf_to_text()` | pdf2image, pytesseract |
| `utils/chunking.py` | `split_text()` | langchain_text_splitters |
| `utils/embeddings.py` | `get_embeddings()` | langchain_huggingface |
| `utils/faiss_store.py` | `build_faiss_index()`, `semantic_search()` | langchain_community, faiss |
| `utils/classifier.py` | `classify_document()` | pure Python |
| `utils/metadata_extractor.py` | `extract_metadata()` | regex, Counter |
| `utils/analytics.py` | `build_analytics()` | regex, Counter |
| `utils/summarizer.py` | `make_summary()` | calls llm.py |
| `utils/llm.py` | `call_mistral()`, `answer_question()` | requests |

### Models

| File | Purpose |
|------|---------|
| `models/schemas.py` | Pydantic request/response models for type-safe APIs |

### Frontend

| File | Purpose |
|------|---------|
| `frontend/src/App.jsx` | Routing + navbar |
| `frontend/src/api.js` | HTTP calls to backend |
| `frontend/src/pages/UploadPage.jsx` | PDF upload |
| `frontend/src/pages/SummaryPage.jsx` | Show summary |
| `frontend/src/pages/MetadataPage.jsx` | Show metadata |
| `frontend/src/pages/AnalyticsPage.jsx` | Show stats |
| `frontend/src/pages/ChatPage.jsx` | Q&A + semantic search |

---

## 5. Data Flow Between Files

```
UploadPage.jsx
    --> api.js (uploadPdf)
        --> backend/routes/upload.py
            --> utils/document_processor.py
                --> ocr.py, classifier.py, metadata_extractor.py
                --> analytics.py, summarizer.py, chunking.py
                --> faiss_store.py (via embeddings.py)
            --> saves data/{doc_id}.json

SummaryPage.jsx --> summary.py --> load JSON
MetadataPage.jsx --> metadata.py --> load JSON
AnalyticsPage.jsx --> analytics.py --> load JSON

ChatPage.jsx --> chat.py --> faiss_store.get_retriever() --> llm.answer_question()
ChatPage.jsx --> search.py --> faiss_store.semantic_search()
```

---

## 6. Core Algorithms Used

1. **OCR** – Tesseract character recognition
2. **Text chunking** – recursive character splitting with overlap
3. **Embeddings** – transformer sentence encoder (MiniLM)
4. **Vector similarity search** – FAISS nearest neighbor search
5. **RAG** – retrieve + prompt LLM
6. **Rule-based classification** – keyword scoring
7. **TF-style keyword extraction** – word frequency counting
8. **Regex entity extraction** – pattern matching

---

## 7. Interview Questions You May Get

### Basic

**Q: What is RAG?**  
A: Retrieval Augmented Generation. We retrieve relevant document chunks first, then pass them to the LLM so answers are grounded in document content and hallucination is reduced.

**Q: Why FAISS?**  
A: FAISS is optimized for fast similarity search over large vector collections. Good for semantic retrieval in document Q&A.

**Q: Why chunk documents?**  
A: Embeddings and LLM context windows work better on smaller pieces. Chunking improves retrieval precision.

**Q: What if OCR is wrong?**  
A: Wrong OCR leads to wrong embeddings and wrong answers. Improvements: image preprocessing, better OCR engine, or hybrid text extraction for digital PDFs.

### Technical

**Q: How are embeddings generated?**  
A: Each text chunk is passed through a HuggingFace sentence transformer model which outputs a fixed-size vector representing semantic meaning.

**Q: Difference between semantic search and keyword search?**  
A: Keyword search matches exact words. Semantic search matches meaning using vector similarity.

**Q: How do you classify documents without training a model?**  
A: Rule-based keyword scoring – count category keywords in text and pick highest score. Simple but explainable for a student project.

**Q: What is stored in FAISS index files?**  
A: Vector representations of chunks + mapping to original text (via LangChain FAISS wrapper files `index.faiss` and `index.pkl`).

**Q: Why FastAPI + React instead of Streamlit?**  
A: Separates frontend/backend, more realistic production architecture, better for demonstrating full-stack AI skills in internships.

### System Design

**Q: How would you scale this?**  
A: Use object storage for PDFs, PostgreSQL for metadata, background workers (Celery) for OCR/indexing, and a vector DB like Pinecone/Weaviate for many documents.

**Q: How do you handle API failures?**  
A: LLM fallback to extractive summary; return clear error messages; optional retry logic.

---

## 8. How to Explain This Project in Interviews (1-Minute Script)

> "I developed an AI Document Intelligence System for processing PDF documents. The user uploads a file through a React frontend. The FastAPI backend performs OCR on scanned PDFs, extracts text, classifies the document into categories like resume or invoice, and extracts metadata such as keywords and entities. I split the document into chunks, generate embeddings using a HuggingFace model, and store them in a FAISS vector index for semantic search. For question answering, I implemented RAG – retrieve top relevant chunks and send them to an LLM with the user question. I also added summarization and basic analytics like page count and word frequency. This project helped me understand the full NLP pipeline from document ingestion to retrieval-augmented generation."

---

## 9. Strengths to Highlight

- End-to-end pipeline (not just a notebook)
- Real OCR + vector search + RAG
- Clean separation: frontend / backend / utils
- REST APIs with Pydantic schemas
- Practical document intelligence features

---

## 10. Honest Limitations (Good to Mention)

- Classification is rule-based, not ML-trained
- OCR quality depends on scan quality
- Single-document scope (not multi-tenant yet)
- Metadata extraction uses regex, not advanced NER
- LLM requires external API key

Mentioning limitations shows you understand the system deeply.

---

## 11. Quick Revision Checklist

- [ ] Can explain upload → OCR → chunk → embed → FAISS flow
- [ ] Can explain RAG in 2 sentences
- [ ] Know which file does what
- [ ] Know APIs and their purpose
- [ ] Can discuss one improvement (better classifier, spaCy NER, etc.)
- [ ] Can draw architecture on whiteboard

---

Good luck with your AI/ML internship interviews!
