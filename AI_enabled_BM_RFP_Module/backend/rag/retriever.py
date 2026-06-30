# This code is used to retrieve the most relevant chunks of text for a given query. Retrieval is the process of finding the most relevant chunks of text for a given query.
# the query vector is the vector of the query. 
# the index is the faiss index. faiss index is the index of the vectors.
# the search is done using the faiss index. search is done using the cosine similarity. cosine similarity is a measure of similarity between two vectors.
# the search is done using the top 5 most relevant chunks of text. top 5 most relevant chunks of text are the 5 chunks of text that are most relevant to the query.
def retrieve(query_vector): # query_vector is the vector of the query.

    D, I = index.search(query_vector, 5) # D is the distance and I is the index of the most relevant chunks of text. 5 is the most relevant chunks of text to be retrieved.

    return I # return the index of the most relevant chunks of text (as indicated in the numerical value - 5 in this case). 

