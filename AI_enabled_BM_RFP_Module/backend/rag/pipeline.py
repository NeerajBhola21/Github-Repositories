# This code is used to perform the RAG pipeline. 
# RAG pipeline is the process of using the RAG technique to answer a question.
# 

from retriever import retrieve # retrieve the most relevant chunks of text for a given query.
# from llm_service import ask_llm # ask the LLM a question.

def rag_query(question): # the question is the question asked to the LLM.

    chunks = retrieve(question) # retrieve the most relevant chunks of text for a given query.

    context = " ".join(chunks) # join the chunks of text into a single string.

    prompt = f""" 
    Use the following context to answer the question. This is the context of the chunks of text that are most relevant to the question.

    {context}

    Question: {question} # the question is the question asked to the LLM. This is the question that the user asked.   
    """

    answer = ask_llm(prompt) # ask the LLM a question.

    return answer # return the answer from the LLM.