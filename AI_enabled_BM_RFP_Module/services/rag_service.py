# services/rag_service.py
# RAG Orchestrator



from vectorstore.faiss_store import search_vectors
from services.llm_service import query_llm

def answer_question(question, bid_id):
    docs = search_vectors(question, bid_id)
    context = "\n".join([d.text for d in docs])

    prompt = f"""
    Answer using ONLY the context below.
    Context:
    {context}

    Question: {question}
    """

    return query_llm(prompt)