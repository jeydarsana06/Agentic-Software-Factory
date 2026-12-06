from google import genai
from config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Say hello. You are connected to the Agentic Software Factory."
)

print("Gemini Connection Successful!")
print(response.text)