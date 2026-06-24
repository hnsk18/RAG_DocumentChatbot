"""Extract title, keywords, and simple entities from text."""

import re
from collections import Counter


def extract_title(text: str) -> str:
    """Use the first non-empty line as document title."""
    for line in text.splitlines():
        clean = line.strip()
        if len(clean) > 3:
            return clean[:120]
    return "Untitled Document"


def extract_keywords(text: str, top_n: int = 10) -> list[str]:
    """Get most frequent meaningful words as keywords."""
    words = re.findall(r"[a-zA-Z]{4,}", text.lower())
    stopwords = {
        "this", "that", "with", "from", "have", "will", "your",
        "their", "about", "which", "when", "where", "there", "these",
        "those", "been", "were", "also", "into", "more", "other",
    }
    filtered = [w for w in words if w not in stopwords]
    counts = Counter(filtered)
    return [word for word, _ in counts.most_common(top_n)]


def extract_entities(text: str) -> dict:
    """Extract simple entities using regex patterns."""
    emails = list(set(re.findall(r"[\w.-]+@[\w.-]+\.\w+", text)))
    dates = list(set(re.findall(r"\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b", text)))
    phones = list(set(re.findall(r"\b\d{10}\b", text)))
    amounts = list(set(re.findall(r"(?:Rs\.?|INR|\$)\s?\d+(?:,\d{3})*(?:\.\d{2})?", text)))

    return {
        "emails": emails[:5],
        "dates": dates[:5],
        "phones": phones[:5],
        "amounts": amounts[:5],
    }


def extract_metadata(text: str, category: str) -> dict:
    """Combine all metadata fields into one dict."""
    return {
        "title": extract_title(text),
        "category": category,
        "keywords": extract_keywords(text),
        "entities": extract_entities(text),
    }
