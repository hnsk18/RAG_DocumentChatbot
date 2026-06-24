"""Extract text from scanned PDFs using OCR."""

from pdf2image import convert_from_path
import pytesseract

POPPLER_PATH = r"C:\Users\hnsk9\poppler-26.02.0\Library\bin"


def pdf_to_text(pdf_path: str) -> str:
    """Convert each PDF page to image and run Tesseract OCR."""
    pages = convert_from_path(
        pdf_path,
        poppler_path=POPPLER_PATH
    )

    text_parts = []
    for page in pages:
        page_text = pytesseract.image_to_string(page)
        text_parts.append(page_text)

    return "\n".join(text_parts)


def get_page_count(pdf_path: str) -> int:
    """Return number of pages in the PDF."""
    pages = convert_from_path(
        pdf_path,
        poppler_path=POPPLER_PATH
    )
    return len(pages)