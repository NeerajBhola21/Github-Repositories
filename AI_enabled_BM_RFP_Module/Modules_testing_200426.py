


from fastapi import FastAPI
from sentence_transformers import SentenceTransformer
from faiss import FAISS
from pymupdf import MuPDF
from pytesseract import pytesseract
from docx import Document
from pandas import DataFrame

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to AI Bid Response Platform!"}

### if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
    print("Server is running on http://127.0.0.1:8000")
    print("Press Ctrl+C to stop the server")
    print("API documentation is available at http://127.0.0.1:8000/docs")
    print("API documentation is available at http://127.0.0.1:8000/redoc")
    print("API documentation is available at http://127.0.0.1:8000/openapi.json")
    print("API documentation is available at http://127.0.0.1:8000/api/v1/docs")
    print("API documentation is available at http://127.0.0.1:8000/api/v1/redoc")
    print("API documentation is available at http://127.0.0.1:8000/api/v1/openapi.json")
    print("API documentation is available at http://127.0.0.1:8000/api/v1/docs")
    print("API documentation is available at http://127.0.0.1:8000/api/v1/redoc")
    print("API documentation is available at http://127.0.0.1:8000/api/v1/openapi.json")

