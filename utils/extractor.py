import pdfplumber

def extract_text_from_pdf(uploaded_file) -> str:
    """
    Extracts text from an uploaded PDF using pdfplumber, which handles
    font encoding and spacing issues (common in Canva/design-tool resumes)
    much better than pypdf.
    """
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()