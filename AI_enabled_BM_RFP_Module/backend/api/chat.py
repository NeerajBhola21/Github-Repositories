# this code is used to handle the chat API.
# the chat API is the API for the chat.
# the chat API is used to answer a question using the RAG pipeline.
# the chat API is used to answer a question using the LLM.
# the chat API is used to answer a question using the RAG pipeline.

import sys
from pathlib import Path

_backend_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(_backend_dir))
sys.path.insert(0, str(_backend_dir / "rag"))

from fastapi import APIRouter
from rag.pipeline import rag_query

router = APIRouter()

@router.post("/chat") # the chat endpoint is the endpoint for the chat API.

def chat(question:str): # the question is the question asked to the LLM.

    answer = rag_query(question) # answer the question using the RAG pipeline.

    return {"answer": answer} # return the answer from the LLM.