import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv(Path("backend/.env"))

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

try:
    print("Searching Google voice library for Flare...")

    result = client.voices.list(
        type_=["prebuilt"],
        search="Flare",
        page_size=50,
    )

    voices = result.voices or []

    if not voices:
        print("No Flare voice found.")
    else:
        for voice in voices:
            print("ID:", getattr(voice, "id", None))
            print("Name:", getattr(voice, "display_name", None))
            print("Gender:", getattr(voice, "gender", None))
            print("Description:", getattr(voice, "description", None))
            print("---")

except Exception as error:
    print("VOICE SEARCH FAILED:", type(error).__name__)
    print("DETAIL:", str(error))
