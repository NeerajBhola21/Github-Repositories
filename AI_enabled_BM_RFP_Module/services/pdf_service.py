# This code file informs the system about the file path from where the pdf files are to read.
# 
# 

# services/pdf_service.py
import fitz

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text