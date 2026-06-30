# this file will contain the service function to extract text from pdf files.
# the locaiton of this file is bid_ai_platform_venv\backend\services\pdf_text_extraction.py

# code for the service function to extract text from pdf files. using pymupdf library.
# import the pymupdf library.
import pymupdf 
import fitz

# create a function to extract text from pdf files. using fitz library.
def extract_text_from_pdf(pdf_file_path):
    # open the pdf file
    pdf_document = fitz.open(pdf_file_path)
    # extract the text from the pdf file
    text = pdf_document.text
    for page in pdf_document:
        text += page.get_text()
    # return the text
    return text
