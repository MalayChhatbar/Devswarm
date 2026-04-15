from __future__ import annotations

from pathlib import Path

from docx import Document
from pypdf import PdfReader


def extract_pdf_text(path: Path) -> str:
    reader = PdfReader(str(path))
    chunks: list[str] = []
    for page in reader.pages:
        chunks.append((page.extract_text() or "").strip())
    return "\n\n".join(chunk for chunk in chunks if chunk)


def extract_docx_text(path: Path) -> str:
    doc = Document(str(path))
    lines = [para.text.strip() for para in doc.paragraphs if para.text.strip()]
    return "\n".join(lines)


def extract_brief(files: list[Path]) -> str:
    sections: list[str] = []
    for file in files:
        suffix = file.suffix.lower()
        text = ""
        if suffix == ".pdf":
            text = extract_pdf_text(file)
        elif suffix == ".docx":
            text = extract_docx_text(file)
        else:
            continue
        if text:
            sections.append(f"# Source: {file.name}\n\n{text}")
    return "\n\n".join(sections).strip()

