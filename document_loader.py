from pathlib import Path
from pypdf import PdfReader
from docx import Document


def load_text(file_path: str):
    path = Path(file_path)

    if path.suffix.lower() == ".txt":
        return path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".pdf":
        return load_pdf(path)
    if path.suffix.lower() == ".docx":
        return load_docx(path)

    raise ValueError("unsupported file type")

def load_pdf(path: Path):
    reader = PdfReader(path)
    pages = []
    for page in reader.pages:
        text = page.extract_text()
        if text:
            pages.append(text)

    return "\n".join(pages)

def load_docx(path: Path):
    document = Document(path)
    paragraphs = []
    for p in document.paragraphs:
        if p.text.strip():
            paragraphs.append(p.text)

    return "\n".join(paragraphs)
    


# text = load_text("documents/MediQuick_Project_Report.docx")
# print(text)