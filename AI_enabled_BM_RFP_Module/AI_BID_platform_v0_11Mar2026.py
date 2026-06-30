# this is the main file for the AI Bid Platform
# this file will contain the main function and the main logic for the AI Bid Platform   

# Phase 1 — Environment Setup

#In order to run this file successfully, we need to have the following libraries installed:
#1. Python
#2. NodeJS
#3. VS Code/Cursor (using this for project development)
#4. Docker
#5. Git


#installed the dev env Python: NodeJS, VS Code/ Cursor (using this), Docker, Git.
#   installed the following core libraries: in the venv:
   # pip install fastapi uvicorn pymupdf pytesseract 
    # - fastapi is the framework that will be used to create the api and 
    # - uvicorn is the server that will run the api and it is used to run the api locally at port 8000. 
    # - pymupdf is used to read the pdf files and it is used to extract the text from the pdf files.
   # - pytesseract is used to read the text from the pdf files.
    # pip install sentence-transformers faiss-cpu 
    # - sentence-transformers is used to convert the text into a vector and 
    # - faiss-cpu is used to store the vectors and perform similarity search.
   # - pip install python-docx pandas 
    # - python-docx is used to read the docx files and it is used to extract the text from the docx files.
    # - pandas is used to store the data in a dataframe.

#Phase 2: Building the basic api for the AI Bid Platform
#- Create a new file in bid_ai_platform_venv\backend\api\main.py


#code for basic api at backend in the file bid_ai_platform_venv\backend\api\main.py:
#from fastapi import FastAPI
#app = FastAPI()
#@app.get("/")
#def read_root():
#    return {"message": "Hello, World!"}

#in the terminal:
#uvicorn main:app --reload # to run the api at http://127.0.0.1:8000 and use ctrl+c to stop the server.  --reload is used to reload the server automatically when the code is changed.
#click on the link http://127.0.0.1:8000 to see the api in the browser.


# Phase 3 — PDF Text Extraction
    #Create service function to extract text from pdf files.
    #Create a new file in bid_ai_platform_venv\backend\services\pdf_text_extraction.py
    #Create a new function in the file bid_ai_platform_venv\backend\services\pdf_text_extraction.py to extract text from pdf files.


# Phase 4 — OCR for image based pdf text extraction 
    #Create service function to extract text from image based pdf files.
    #Create a new file in bid_ai_platform_venv\backend\services\ocr_text_extraction.py
    #Create a new function in the file bid_ai_platform_venv\backend\services\ocr_text_extraction.py to extract text from image based pdf files.
# in venv bash: pip install pytesseract pillow

#######
# ####
# ###
# # Phase 5 — Text Extraction from Docx files refer chatgpt - AI Bid Response Project Proposal Guide for more details.
    #Create service function to extract text from docx files.
    #Create a new file in bid_ai_platform_venv\backend\services\docx_text_extraction.py
    #Create a new function in the file bid_ai_platform_venv\backend\services\docx_text_extraction.py to extract text from docx files.


