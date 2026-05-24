"""
Utility helpers for MIMO Language Tutor
"""
import re
from typing import List, Dict, Any


def sanitize_input(text: str) -> str:
    """Remove potentially harmful characters from input."""
    return re.sub(r'[<>]', '', text).strip()


def format_response(data: Dict[str, Any]) -> str:
    """Format a response dict into readable text."""
    parts = []
    for k, v in data.items():
        if k != "status":
            parts.append(f"{k.title()}: {v}")
    return "\n".join(parts)


def chunk_text(text: str, max_len: int = 2000) -> List[str]:
    """Split text into chunks for API limits."""
    words = text.split()
    chunks, current = [], []
    for w in words:
        current.append(w)
        if len(" ".join(current)) > max_len:
            chunks.append(" ".join(current))
            current = []
    if current:
        chunks.append(" ".join(current))
    return chunks
