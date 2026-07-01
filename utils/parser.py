import pdfplumber
from docx import Document


def extract_text_from_pdf(file_path):

    text = ""

    with pdfplumber.open(file_path) as pdf:

        for page in pdf.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def extract_text_from_docx(file_path):

    text = ""

    document = Document(file_path)

    for para in document.paragraphs:
        text += para.text + "\n"

    return text