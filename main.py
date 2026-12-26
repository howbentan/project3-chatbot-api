import secrets

from dotenv import load_dotenv
from google import genai
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

load_dotenv()
client = genai.Client()
app = FastAPI()

histories = {}
stats = {"messages": 0}
class ChatRequest(BaseModel):
    user: str 
    message:str

@app.get("/") ##the url page
def home():
    return {"message": "52 Bomboclaat chicken nuggets"}

@app.get("/start")
def start():
    user = secrets.token_urlsafe(16) ## this is to create a long random code, so that it is different for each user, and harder to guess
    histories[user] = [] 
    return {"user": user}

@app.post("/chat")
def chat(request: ChatRequest): # It gets something called request, and it must be a filled-in ChatRequest
    user = request.user # reads the user space on that request form
    message = request.message
    if user not in histories:
        raise HTTPException(status_code = 404, detail = "Visit /start first")
    history = histories[user]
    if len(history) >= 30:
        raise HTTPException(status_code=429, detail = "Message limit reached") ## 429 stands for too many messages
    if stats["messages"] >= 200:
        raise HTTPException(status_code = 429, detail = "The chatbot is resting, try later")
    stats["messages"] += 1
    history.append({"type": "user_input","content":[{"type":"text","text":message}]})
    try:
        reply = client.interactions.create(
            model = "gemini-3.5-flash-lite",
            input = history,
            store = False,
    )
    except Exception as error:
        print(f"Gemini failed: {error}")
        history.pop()
        raise HTTPException(status_code=502, detail = "The AI is not available, try again")
    for step in reply.steps:
        history.append(step.model_dump())
    return {"reply": reply.output_text, "pages": len(history)}