"""Basic document analytics."""

import re
from collections import Counter


def count_words(text: str) -> int:
    """Count words in text."""
    words = re.findall(r"\b\w+\b", text)
    return len(words)


def count_keywords(text: str, top_n: int = 15) -> list[dict]:
    """Return keyword frequency list."""
    words = re.findall(r"[a-zA-Z]{4,}", text.lower())
    stopwords = {
        "this", "that", "with", "from", "have", "will", "your",
        "their", "about", "which", "when", "where", "there",
    }
    filtered = [w for w in words if w not in stopwords]
    counts = Counter(filtered)
    return [{"word": w, "count": c} for w, c in counts.most_common(top_n)]


def build_analytics(text: str, page_count: int) -> dict:
    """Build analytics object for a document."""
    return {
        "pages": page_count,
        "word_count": count_words(text),
        "char_count": len(text),
        "keyword_counts": count_keywords(text),
    }
