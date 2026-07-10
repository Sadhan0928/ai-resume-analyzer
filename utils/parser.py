import pdfplumber
import docx


# =====================================================
# Extract Text From PDF
# =====================================================

def extract_text_from_pdf(file_path):

    extracted_text = ""

    try:

        with pdfplumber.open(file_path) as pdf:

            for page in pdf.pages:

                page_text = page.extract_text()

                if page_text:

                    extracted_text += page_text + "\n"

    except Exception as error:

        print(f"PDF Error : {error}")

    return extracted_text


# =====================================================
# Extract Text From DOCX
# =====================================================

def extract_text_from_docx(file_path):

    extracted_text = ""

    try:

        document = docx.Document(file_path)

        for paragraph in document.paragraphs:

            extracted_text += paragraph.text + "\n"

    except Exception as error:

        print(f"DOCX Error : {error}")

    return extracted_text