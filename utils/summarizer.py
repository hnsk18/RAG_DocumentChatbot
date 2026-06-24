"""Document summarization helpers."""

from utils.llm import summarize_text


def make_summary(text: str) -> str:
    """Create summary using LLM if available, else extractive fallback."""
    if not text.strip():
        return "No text found in document."

    # Try LLM summary first
    try:
        summary = summarize_text(text)
        if summary and "MISTRAL_API_KEY" not in summary:
            return summary
    except Exception:
        pass

    # Simple extractive fallback: first few sentences
    sentences = text.replace("\n", " ").split(".")
    clean = [s.strip() for s in sentences if len(s.strip()) > 20]
    if not clean:
        return text[:500]
    return ". ".join(clean[:5]) + "."
