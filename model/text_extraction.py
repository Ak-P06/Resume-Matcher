import os
from PyPDF2 import PdfReader
from docx import Document

def extract_text(file_path=None, raw_text=None):
    """
    Extract text from a PDF/DOCX file or accept raw text directly.
    
    Args:
        file_path (str, optional): Path to PDF/DOCX file
        raw_text (str, optional): Direct text input
    
    Returns:
        str: Cleaned extracted text
    """
    
    if raw_text is not None:
        # Use raw text directly
        text = raw_text
    elif file_path is not None:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        _, ext = os.path.splitext(file_path)
        ext = ext.lower()

        text = ""
        if ext == ".pdf":
            reader = PdfReader(file_path)
            for page in reader.pages:
                text += page.extract_text() + " "
        elif ext == ".docx":
            doc = Document(file_path)
            for para in doc.paragraphs:
                text += para.text + " "
        else:
            raise ValueError("Unsupported file type. Only PDF and DOCX are supported.")
    else:
        raise ValueError("Either file_path or raw_text must be provided.")

    # Basic cleaning
    cleaned_text = " ".join(text.split())
    return cleaned_text
