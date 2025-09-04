from fastapi import APIRouter
from models.schemas import ChatRequest, ChatResponse
from services.bot_service import hybrid_chat

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("", response_model=ChatResponse)
def chat(req: ChatRequest):
    return hybrid_chat(req)
