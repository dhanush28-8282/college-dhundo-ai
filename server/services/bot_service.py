from models.schemas import ChatRequest, ChatResponse
from services.cohere_service import CohereClient


RULES = [
    "You are College Finder B assistant.",
    "Be concise and helpful.",
]

def rules_only_reply(message: str) -> str:
    return f"(Rules) I am College Finder B. You said: {message}"

def hybrid_chat(req: ChatRequest) -> ChatResponse:
    mode = req.mode
    if mode == "rules":
        reply = rules_only_reply(req.message)
        return ChatResponse(reply=reply, sources=None, mode=mode)

    if mode == "cohere":
        reply = CohereClient.generate(f"{RULES}\nUser: {req.message}\nAssistant:")
        return ChatResponse(reply=reply, sources=["cohere"], mode=mode)

    system = "\n".join(RULES)
    cohere_out = CohereClient.generate(f"{system}\nUser: {req.message}\nAssistant:")
    reply = f"{cohere_out}"
    return ChatResponse(reply=reply, sources=["cohere", "rules"], mode="hybrid")
