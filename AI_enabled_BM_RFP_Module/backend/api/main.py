from fastapi import FastAPI
import warnings
warnings.filterwarnings("ignore")
import os
import uvicorn

# Create a FastAPI instance
app = FastAPI()

from chat import router as chat_router
app.include_router(chat_router)

# Define a path operation (an API endpoint)
@app.get("/") # root endpoint
def read_root(): #read_root function
    return {"message": "Welcome to AI Bid Response Platform! Prepared by: NEERAJ KUMAR BHOLA"} # return a simple Welcome message
    

#open the browser at http://127.0.0.1:8000
import webbrowser
webbrowser.open("http://127.0.0.1:8000")
if __name__ == "__main__":
    # Optional: suppress Node/Electron warnings for processes you launch from here
    os.environ.setdefault("NODE_NO_WARNINGS", "1")
    uvicorn.run("main:app", host="127.0.0.1",  port = 8000, reload= False)
    # uvicorn.run("main:app", host="http://www.google.com")#,  port = 8000, reload= False)

