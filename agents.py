import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(
    api_key=API_KEY
)

MODEL = "gemini-flash-lite-latest"

def run_agent(prompt):

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            return response.text

        except Exception as e:

            print(f"Retry {attempt+1}/3 : {e}")
            time.sleep(3)

    return "❌ Model unavailable. Try again later."