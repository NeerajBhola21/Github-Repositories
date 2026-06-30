# This code is used to ask the LLM a question. Calls the internal enterprise LLM API.
# the prompt is the question asked to the LLM.
# the response is the answer from the LLM.
# the response is returned in JSON format.
# the response is returned in the format of the question and the answer.
# the internal_llm_api is the API of the LLM.

import requests # import the requests library. requests is a library for making HTTP requests.

def ask_llm(prompt): # prompt is the question asked to the LLM.     

    response = requests.post( # post is a method of the requests library. post is used to send a POST request to the server.
        "http://localhost:8000/", # this is the placeholder for the internal llm web link or address where output will be generated.
        json={"prompt": "Ask you the question or query here: "} # json is a method of the requests library. json is used to send a JSON request to the server.
    ) # response is the response from the LLM. response is in JSON format.

    return response.json() # return the response from the LLM. response is in JSON format.