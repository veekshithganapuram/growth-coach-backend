from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os

load_dotenv()
app = FastAPI()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    google_api_key=os.getenv("GEMINI_API_KEY")
)

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat_with_coach(request: ChatRequest):
    response = llm.invoke(request.message)
    return {"reply": response.content}

@app.get("/")
async def root():
    return {"status": "Growth Coach API is running!"}
