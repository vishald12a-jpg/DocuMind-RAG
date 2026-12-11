"""Read text from PDF files."""
from io import BytesIO
from typing import Any

from pypdf import PdfReader


def extract_pdf_pages(pdf_bytes: bytes) -> list[dict[str, Any]]:
    """Return non-empty PDF pages as [{page: 1-based page number, text: ...}]."""
    try:
        reader = PdfReader(BytesIO(pdf_bytes))
        if reader.is_encrypted:
            try:
                reader.decrypt("")
            except Exception as exc:  # pragma: no cover - depends on input PDF
                raise ValueError("This PDF is password-protected and cannot be opened.") from exc
    except Exception as exc:
        if isinstance(exc, ValueError):
            raise
        raise ValueError(f"Could not read this PDF: {exc}") from exc

    pages: list[dict[str, Any]] = []
    for page_number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        if text:
            pages.append({"page": page_number, "text": text})

    if not pages:
        raise ValueError(
            "No selectable text was found. This may be a scanned/image-only PDF. "
            "Use a text-based PDF; OCR is not included in this beginner version."
        )

    return pages
