"""Upload validation + PDF text extraction (PyMuPDF), cleaning and chunking."""

import re
import unicodedata
from dataclasses import dataclass
from pathlib import PurePath

import pymupdf as fitz  # PyMuPDF
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.core.errors import AppError

# extension -> (canonical mime, accepted client mimes, magic-bytes prefixes)
ALLOWED_TYPES: dict[str, tuple[str, set[str], tuple[bytes, ...]]] = {
    ".pdf": ("application/pdf", {"application/pdf", "application/x-pdf"}, (b"%PDF-",)),
    ".png": ("image/png", {"image/png"}, (b"\x89PNG\r\n\x1a\n",)),
    ".jpg": ("image/jpeg", {"image/jpeg", "image/jpg"}, (b"\xff\xd8\xff",)),
    ".jpeg": ("image/jpeg", {"image/jpeg", "image/jpg"}, (b"\xff\xd8\xff",)),
}
MAX_FILENAME_LEN = 150


@dataclass
class ValidatedUpload:
    extension: str
    mime_type: str
    display_name: str


def sanitize_display_name(filename: str) -> str:
    """Name shown in the UI only. Never used to build a storage path."""
    name = PurePath(filename.replace("\\", "/")).name
    name = unicodedata.normalize("NFKC", name)
    name = re.sub(r"[^\w.\- ()]", "_", name).strip(" .")
    return (name or "document")[:MAX_FILENAME_LEN]


def validate_upload(filename: str | None, content_type: str | None, data: bytes, max_bytes: int) -> ValidatedUpload:
    if not filename:
        raise AppError(422, "UPLOAD_INVALID_FILENAME", "A file name is required.")
    display = sanitize_display_name(filename)
    ext = PurePath(display).suffix.lower()
    if ext not in ALLOWED_TYPES:
        raise AppError(
            415, "UPLOAD_UNSUPPORTED_TYPE",
            "Unsupported file type. Allowed types: PDF, PNG, JPEG.",
        )
    canonical, accepted_mimes, magic = ALLOWED_TYPES[ext]
    if content_type and content_type.split(";")[0].strip().lower() not in accepted_mimes | {"application/octet-stream"}:
        raise AppError(415, "UPLOAD_MIME_MISMATCH", "The file's MIME type does not match its extension.")
    if len(data) == 0:
        raise AppError(422, "UPLOAD_EMPTY_FILE", "The uploaded file is empty.")
    if len(data) > max_bytes:
        raise AppError(413, "UPLOAD_TOO_LARGE", f"File is too large. Maximum size is {max_bytes // (1024 * 1024)} MB.")
    if not data.startswith(magic):
        raise AppError(
            422, "UPLOAD_CONTENT_MISMATCH",
            "The file content does not match its type (the file may be corrupt or mislabeled).",
        )
    return ValidatedUpload(extension=ext, mime_type=canonical, display_name=display)


@dataclass
class ExtractionResult:
    status: str  # EXTRACTED / EMPTY / SCANNED_NO_TEXT
    text: str
    page_count: int
    message: str | None = None


def extract_pdf_text(data: bytes) -> ExtractionResult:
    """Extract text with PyMuPDF. Corrupt/encrypted PDFs raise a 422 AppError."""
    try:
        doc = fitz.open(stream=data, filetype="pdf")
    except Exception:
        raise AppError(422, "PDF_CORRUPT", "The PDF file is corrupt or unreadable and could not be processed.")
    try:
        if doc.needs_pass or doc.is_encrypted:
            raise AppError(422, "PDF_ENCRYPTED", "The PDF is password-protected and cannot be processed.")
        if doc.page_count == 0:
            raise AppError(422, "PDF_CORRUPT", "The PDF has no pages and could not be processed.")
        parts: list[str] = []
        has_images = False
        try:
            for page in doc:
                parts.append(page.get_text("text"))
                if page.get_images(full=False):
                    has_images = True
        except Exception:
            raise AppError(422, "PDF_EXTRACTION_FAILED", "Text could not be extracted from this PDF (the file may be damaged).")
        text = clean_text("\n".join(parts))
        if text:
            return ExtractionResult("EXTRACTED", text, doc.page_count)
        if has_images:
            return ExtractionResult(
                "SCANNED_NO_TEXT", "", doc.page_count,
                "This PDF appears to be scanned (image-only). The file was stored, but no text could be "
                "extracted, so it is not searchable by the AI assistant.",
            )
        return ExtractionResult(
            "EMPTY", "", doc.page_count,
            "This PDF contains no text. The file was stored, but it is not searchable by the AI assistant.",
        )
    finally:
        doc.close()


def clean_text(text: str) -> str:
    text = text.replace("\x00", " ")
    text = unicodedata.normalize("NFKC", text)
    text = re.sub(r"[ \t\f\v]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=120, separators=["\n\n", "\n", ". ", " ", ""])


def chunk_text(text: str) -> list[str]:
    if not text.strip():
        return []
    return [c.strip() for c in _splitter.split_text(text) if c.strip()]
