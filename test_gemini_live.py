import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(Path("backend/.env"))

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is missing from backend/.env")

client = genai.Client(
    api_key=api_key,
    http_options=types.HttpOptions(api_version="v1beta"),
)

async def main():
    print("Connecting to Gemini Live...")

    config = types.LiveConnectConfig(
        response_modalities=["AUDIO"],
        speech_config=types.SpeechConfig(
            voice_config=types.VoiceConfig(
                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                    voice_name="Aoede"
                )
            )
        ),
        output_audio_transcription=types.AudioTranscriptionConfig(),
        system_instruction="You are NOVA. Speak naturally and warmly. Introduce yourself briefly.",
    )

    try:
        async with client.aio.live.connect(
            model="gemini-3.8-live",
            config=config,
        ) as session:

            print("LIVE CONNECTION SUCCESSFUL!")

            await session.send_client_content(
                turns=types.Content(
                    role="user",
                    parts=[types.Part(text="Hello NOVA. Introduce yourself.")],
                ),
                turn_complete=True,
            )

            audio_received = False

            async with asyncio.timeout(45):
                async for message in session.receive():
                    content = message.server_content

                    if not content:
                        continue

                    if content.output_transcription:
                        print("NOVA:", content.output_transcription.text)

                    if content.model_turn:
                        for part in content.model_turn.parts:
                            if part.inline_data:
                                audio_received = True
                                print("Audio received:", len(part.inline_data.data), "bytes")

                    if content.turn_complete:
                        break

            print("AUDIO GENERATED:", audio_received)

    except Exception as error:
        print("TEST FAILED:", type(error).__name__)
        print("DETAIL:", str(error))

asyncio.run(main())
