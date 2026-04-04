# pdfplumber loading + clean_text function + Document conversion
import pdfplumber
import re
from langchain_core.documents import Document
from config.settings import PDF_PATH

def clean_text(text: str) -> str:
    text = re.sub(r' +', ' ', text)
    text = re.sub(r'\n{3,}', '\n\n', text)
    return text.strip()

def load_pdf(path: str = PDF_PATH) -> list[Document]:
    pages_clean = []
    with pdfplumber.open(path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text(layout=True)
            if text:
                pages_clean.append({
                    "content": clean_text(text),
                    "page": i
                })

    return [
        Document(
            page_content=page["content"],
            metadata={
                "page": page["page"],
                "source": path,
                "year": 2025,
                "report_type": "annual"
            }
        )
        for page in pages_clean
    ]