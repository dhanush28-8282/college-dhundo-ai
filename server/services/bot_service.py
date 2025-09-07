# server/services/bot_service.py

from models.schemas import ChatRequest, ChatResponse
from services.cohere_service import CohereClient
import csv
import os

# ---- Load college data from CSV ----
COLLEGE_CSV_PATH = os.path.join(os.path.dirname(__file__), "..", "college_data.csv")
COLLEGE_DATA = []

if os.path.exists(COLLEGE_CSV_PATH):
    with open(COLLEGE_CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            COLLEGE_DATA.append(row)

# ---- Rules for the AI ----
RULES = [
    "You are College Finder B assistant.",
    "Be concise, helpful, and factual.",
    "Answer questions about colleges in Mumbai including cutoffs, courses, placements, and rankings.",
    "If information is unknown, say 'I don't have that information.'"
]

# ---- Helper: search college info ----
def lookup_college(user_message: str) -> str:
    """
    Searches the CSV for any college name mentioned in user_message.
    Returns formatted info to include in AI prompt.
    """
    found_info = []
    message_lower = user_message.lower()
    for college in COLLEGE_DATA:
        name = college.get("name", "").lower()
        if name and name in message_lower:
            info = f"{college.get('name')} - Courses: {college.get('courses', 'N/A')}, Cutoff: {college.get('cutoff', 'N/A')}, Rank: {college.get('rank', 'N/A')}"
            found_info.append(info)
    return "\n".join(found_info) if found_info else ""

# ---- Rule-only mode ----
def rules_only_reply(message: str) -> str:
    return f"(Rules) I am College Finder B. You said: {message}"

# ---- Hybrid chat function ----
def hybrid_chat(req: ChatRequest) -> ChatResponse:
    mode = req.mode
    user_message = req.message.strip()

    if mode == "rules":
        reply = rules_only_reply(user_message)
        return ChatResponse(reply=reply, sources=None, mode=mode)

    # Lookup college info for more factual context
    college_context = lookup_college(user_message)
    context_text = f"Contextual college info:\n{college_context}" if college_context else ""

    # Build the Cohere prompt
    cohere_prompt = f"""
{'\n'.join(RULES)}
{context_text}

User: {user_message}
Assistant:
"""

    # Call Cohere
    try:
        cohere_out = CohereClient.generate(cohere_prompt)
    except Exception as e:
        cohere_out = "⚠️ Failed to generate response from Cohere."

    # Return response
    if mode == "cohere":
        return ChatResponse(reply=cohere_out, sources=["cohere"], mode=mode)

    # Hybrid mode: combine rules + Cohere
    reply = f"{cohere_out}"
    return ChatResponse(reply=reply, sources=["cohere", "rules"], mode="hybrid")
