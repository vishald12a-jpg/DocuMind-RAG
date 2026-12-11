"""Split page text into overlapping word-based chunks."""
from typing import Any


def create_chunks(
    pages: list[dict[str, Any]],
    chunk_size_words: int = 180,
    overlap_words: int = 30,
) -> list[dict[str, Any]]:
    """Create chunks while retaining each chunk's original PDF page number."""
    if chunk_size_words <= 0:
        raise ValueError("chunk_size_words must be greater than zero")
    if overlap_words < 0 or overlap_words >= chunk_size_words:
        raise ValueError("overlap_words must be between 0 and chunk_size_words - 1")

    chunks: list[dict[str, Any]] = []
    global_chunk_index = 0
    step = chunk_size_words - overlap_words

    for page in pages:
        words = page["text"].split()
        if not words:
            continue

        for start in range(0, len(words), step):
            part = words[start : start + chunk_size_words]
            if not part:
                break
            chunk_text = " ".join(part).strip()
            if chunk_text:
                chunks.append(
                    {
                        "text": chunk_text,
                        "page": int(page["page"]),
                        "chunk_index": global_chunk_index,
                    }
                )
                global_chunk_index += 1
            if start + chunk_size_words >= len(words):
                break

    return chunks
