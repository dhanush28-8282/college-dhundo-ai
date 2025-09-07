import os
from dotenv import load_dotenv
import cohere

# Load environment variables
load_dotenv()
api_key = os.getenv("COHERE_API_KEY")

print("🔑 Cohere API Key loaded." if api_key else "🔑 Cohere API Key not found!")

# Instantiate the Cohere client
co = cohere.Client(api_key)

# Send a simple chat message
response = co.chat(
    message="Hello!",
    model="command-r-plus",  # Or use: command-r, command-r-plus, command-r-plus:latest, etc.
)

# Print the response
if response.text:
    print("✅ Response:", response.text)
else:
    print("❌ No response returned.")
