from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def home():
    return {"message": "LLM Gateway Running Successfully"}



class ChatRequest(BaseModel):
    prompt: str

@app.post("/chat")
async def chat(req: ChatRequest):
    return {
        "response": f"You said: {req.prompt}"
    }
        
        
        
        
        
