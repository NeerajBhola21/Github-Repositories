# This code is used to embed the text into a vector space. Embeddings convert text → vectors.
# Use the all-MiniLM-L6-v2 model for embedding the text.    
# install the sentence_transformers library using the command: pip install sentence-transformers in bash terminal.
# chunks = ["This is a sample text", "This is another sample text", "This is a third sample text"]
# this code is used for semantic search of the text. it is used to find the most relevant chunks of text for a given query.


from sentence_transformers import SentenceTransformer # import the SentenceTransformer class from the sentence_transformers library. SentenceTransformer is a class that is used to embed the text into a vector space. 

model = SentenceTransformer("all-MiniLM-L6-v2") # use the all-MiniLM-L6-v2 model for embedding the text.

def embed_text(chunks): # chunks is the list of chunks of text to be embedded.

    embeddings = model.encode(chunks) # encode the chunks into embeddings.

    return embeddings # return the list of embeddings.