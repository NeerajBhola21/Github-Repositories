# LLMs cannot process huge documents.
# So we break text into chunks.

# This code is used to chunk the big pdf document text into smaller chunks of 5000 words.
# adjust the size of the chunk as per the need of the project. for bigger documents, increase the size of the chunk.

def chunk_text(text, size=5000): # size is the number of words in each chunk.

    words = text.split() # split the text into words.

    chunks = [] # create a blank list to store the chunks.

    for i in range(0, len(words), size):
        chunk = " ".join(words[i:i+size]) # join the words into a chunk.
        chunks.append(chunk) # append the chunk to the list.    

    return chunks # return the list of chunks.
