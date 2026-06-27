import os
import re

import pdfplumber
from docx import Document


def _clean_text(text: str) -> str:
    """
    Clean extracted resume text.
    """

    if not text:
        return ""

    text = text.replace("\x00", " ")
    text = text.replace("\t", " ")
    text = text.replace("\r", " ")
    text = text.replace("\n", " ")

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def extract_pdf_text(file_path: str) -> str:
    """
    Extract text from PDF using pdfplumber.
    """

    pages = []

    with pdfplumber.open(file_path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                pages.append(page_text)

    return _clean_text(" ".join(pages))


def extract_docx_text(file_path: str) -> str:
    """
    Extract text from DOCX.
    """

    document = Document(file_path)

    paragraphs = []

    for paragraph in document.paragraphs:

        if paragraph.text.strip():
            paragraphs.append(paragraph.text)

    return _clean_text(" ".join(paragraphs))


def extract_resume_text(file_path: str) -> str:
    """
    Detect resume type and extract text.
    """

    if not os.path.exists(file_path):
        raise FileNotFoundError(file_path)

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return extract_pdf_text(file_path)

    if extension == ".docx":
        return extract_docx_text(file_path)

    raise ValueError(
        "Unsupported file format. Only PDF and DOCX are supported."
    )