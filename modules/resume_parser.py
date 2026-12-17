from pathlib import Path
from io import BytesIO
from pypdf import PdfReader
from docx import Document

ALLOWED = {".pdf", ".docx"}

def extract_text(filename: str, content: bytes) -> str:
    suffix = Path(filename).suffix.lower()
    if suffix not in ALLOWED:
        raise ValueError("Only PDF and DOCX files are supported.")
    if not content:
        raise ValueError("The uploaded file is empty.")
    if suffix == ".pdf":
        try:
            reader = PdfReader(BytesIO(content))
            if reader.is_encrypted:
                raise ValueError("Password-protected PDFs are not supported.")
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
        except ValueError:
            raise
        except Exception as exc:
            raise ValueError(f"Could not read this PDF: {exc}") from exc
    else:
        try:
            doc = Document(BytesIO(content))
            text = "\n".join(p.text for p in doc.paragraphs)
            for table in doc.tables:
                for row in table.rows:
                    text += "\n" + " | ".join(cell.text for cell in row.cells)
        except Exception as exc:
            raise ValueError(f"Could not read this DOCX: {exc}") from exc
    if not text.strip():
        raise ValueError("No readable text was found. This may be a scanned/image-only resume.")
    return text.strip()
