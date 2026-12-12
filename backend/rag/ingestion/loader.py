
from pathlib import Path


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def load_pdf(file_path: str) -> str:
    """Extract text from a PDF file."""
    from pypdf import PdfReader

    reader = PdfReader(file_path)

    pages = []
    for page in reader.pages:
        text = page.extract_text() or ""
        if text.strip():
            pages.append(text)

    return "\n".join(pages)


def load_docx(file_path: str) -> str:
    """Extract text from a Word document."""
    from docx import Document

    document = Document(file_path)

    paragraphs = [
        paragraph.text.strip()
        for paragraph in document.paragraphs
        if paragraph.text.strip()
    ]

    return "\n".join(paragraphs)


def load_txt(file_path: str) -> str:
    """Read a text file."""
    path = Path(file_path)

    return path.read_text(encoding="utf-8")


def load_document(file_path: str) -> dict:
    """Load a supported document and return its text and metadata."""
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file format: {path.suffix}"
        )

    extension = path.suffix.lower()

    if extension == ".pdf":
        content = load_pdf(str(path))
    elif extension == ".docx":
        content = load_docx(str(path))
    else:
        content = load_txt(str(path))

    if not content.strip():
        raise ValueError("The document contains no readable text.")

    return {
        "content": content,
        "metadata": {
            "filename": path.name,
            "file_type": extension.replace(".", ""),
            "file_path": str(path.resolve()),
        },
    }
