"""Rule-based document classification (simple keyword matching)."""

DOCUMENT_TYPES = {
    "resume": ["resume", "curriculum vitae", "cv", "experience", "skills", "education"],
    "invoice": ["invoice", "bill", "amount due", "tax", "payment", "total"],
    "research_paper": ["abstract", "introduction", "methodology", "references", "doi", "journal"],
    "legal_doc": ["agreement", "contract", "party", "whereas", "clause", "legal", "court"],
}


def classify_document(text: str) -> dict:
    """
    Classify document type using keyword scores.
    Returns category and confidence (0-1).
    """
    lower_text = text.lower()
    scores = {}

    for doc_type, keywords in DOCUMENT_TYPES.items():
        score = sum(1 for word in keywords if word in lower_text)
        scores[doc_type] = score

    best_type = max(scores, key=scores.get)
    best_score = scores[best_type]

    if best_score == 0:
        return {"category": "general", "confidence": 0.5}

    total_hits = sum(scores.values()) or 1
    confidence = round(best_score / total_hits, 2)

    return {"category": best_type, "confidence": confidence}
