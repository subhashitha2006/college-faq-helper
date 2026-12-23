import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

if not key:
    sys.exit("No API key found in .env file.")

url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

response = requests.post(
    url,
    headers={
        "Content-Type": "application/json",
        "x-goog-api-key": key
    },
    json={
        "contents": [
            {
                "parts": [
                    {
                        "text": "Explain what an API is to a college student in two sentences."
                    }
                ]
            }
        ]
    },
    timeout=30
)

print("Status:", response.status_code)

if response.status_code != 200:
    print("Request failed. Check the model name, API key and API access.")
    sys.exit(1)

data = response.json()
print(data["candidates"][0]["content"]["parts"][0]["text"])