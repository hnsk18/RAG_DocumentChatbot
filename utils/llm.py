"""Simple LLM wrapper using Mistral API."""

import os
import requests
from typing import Optional


def call_mistral(prompt: str, max_tokens: int = 300) -> str:
    """Send a prompt to Mistral and return the text response."""
    api_key = os.getenv("MISTRAL_API_KEY")
    if not api_key:
        return "LLM not configured. Set MISTRAL_API_KEY environment variable."

    url = "https://api.mistral.ai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    body = {
        "model": "mistral-small-latest",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3,
        "max_tokens": max_tokens,
    }

    response = requests.post(url, json=body, headers=headers, timeout=60)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def answer_question(context: str, question: str) -> str:
    """RAG-style Q&A using retrieved context."""
    prompt = f"""Answer ONLY using the context below.
If the answer is not in the context, say "Not found in document".

Context:
{context}

Question: {question}

Answer:"""
    return call_mistral(prompt, max_tokens=250)


def summarize_text(text: str, max_chars: int = 4000) -> str:
    """Generate a short summary of document text."""
    trimmed = text[:max_chars]
    prompt = f"""Summarize the following document in 5-8 bullet points.
Keep it simple and factual.

Document:
{trimmed}

Summary:"""
    return call_mistral(prompt, max_tokens=400)
