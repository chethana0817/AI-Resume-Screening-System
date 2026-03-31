import pdfplumber

def parse_resume(file_path):
    """
    Extract text from a PDF resume.
    """
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text