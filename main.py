
import logging

from fastapi import FastAPI, HTTPException

from src.schemas import ChatRequest, ChatResponse
from src.agent import run_agent

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="E-commerce AI Assistant",
    version="1.0.0"
)

@app.get("/")
def home():
    return {"message": "E-commerce AI Assistant is running"}

@app.get("/health")
def health():
    return {"message": "healthy"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    if not request.message.strip():
         raise HTTPException(
            status_code=400,
            detail="Message cannot be blank"
        )
    try:
        logger.info("chat request received")
        answer = run_agent(request.message)
        return ChatResponse(answer=answer)

    except Exception:
        logger.exception("Agent execution failed")


        raise HTTPException(
            status_code=500,
            detail="Unable to process your request"
        )



