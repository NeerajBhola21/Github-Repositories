# This code is used to store the vectors in a faiss index. Faiss is a library for efficient similarity search and clustering of dense vectors. FAISS performs fast similarity search.
# install the faiss library using the command: pip install faiss-cpu in bash terminal.
# the dimension of the vectors is 384. This is the number of dimensions of the embeddings. number of dimensions of the embeddings is the number of dimensions of the vector space.
# the index is a flat L2 index. L2 index is a type of index that is used to store the vectors in a faiss index.
# the vectors are added to the index using the add_vectors function.
# the index is used to search for the most relevant vectors for a given query.
# the search is done using the search_vectors function. search_vectors function is used to search for the most relevant vectors for a given query.
# the search is done using the faiss index. faiss index is used to search for the most relevant vectors for a given query.
# the search is done using the cosine similarity. cosine similarity is a measure of similarity between two vectors.


import faiss # import the faiss library.
import numpy as np # import the numpy library.

dimension = 384 # dimension is the number of dimensions of the embeddings.

index = faiss.IndexFlatL2(dimension) # create a flat L2 index.

def add_vectors(vectors): # vectors is the list of vectors to be added to the index.

    index.add(np.array(vectors)) # add the vectors to the index.