from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
history = []

client = genai.Client(api_key=api_key)

while True:
    message = input("You: ")
    if message.lower() == "exit":
        break
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=message
    )
    history.append(("You", message))
    history.append(("Gemini", response.text))
    print ("Gemini: " + response.text + "\n")