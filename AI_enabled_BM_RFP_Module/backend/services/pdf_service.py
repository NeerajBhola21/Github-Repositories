# this file will contain the service function to extract text from pdf files.
# the locaiton of this file is bid_ai_platform_venv\backend\services\pdf_text_extraction.py

# code for the service function to extract text from pdf files. using pymupdf library. pymupdf is very fast in reading text but cannot read the scanned pages / images in the pdf file.
# import the pymupdf library.
import pymupdf # pymupdf is a library to extract text from pdf files.
import fitz # fitz is a library to extract text from pdf files. fitz is very slow in reading text but can read the scanned pages / images in the pdf file.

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
