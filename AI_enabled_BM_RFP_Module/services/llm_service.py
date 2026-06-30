# This code is used to ask the LLM a question.
# the prompt is the question asked to the LLM.
# the response is the answer from the LLM.
# the response is returned in JSON format.
# the response is returned in the format of the question and the answer.
# the internal_llm_api is the API of the LLM.

import requests

def ask_llm(prompt):

    response = requests.post(
        "http://localhost:8000/", # this is the placeholder for the internal llm web link or address where output will be generated.
        json={"prompt": "Ask you the question or query here: "}
    )

    return response.json()