import asyncio
import json
import websockets

async def main():
    uri = "ws://localhost:8000/api/voice"

    print("Connecting to NOVA voice server...")

    try:
        async with websockets.connect(
            uri,
            origin="http://localhost:5173",
            open_timeout=30,
        ) as websocket:

            print("WebSocket connected!")

            response = await asyncio.wait_for(
                websocket.recv(),
                timeout=60,
            )

            if isinstance(response, bytes):
                print("Received unexpected binary audio.")
            else:
                data = json.loads(response)
                print("Server response:", data)

                if data.get("type") == "ready":
                    print("SUCCESS: Gemini Live voice connection established!")

                elif data.get("type") == "error":
                    print("VOICE ERROR:", data.get("message"))

    except Exception as error:
        print("CONNECTION FAILED:", type(error).__name__)
        print("DETAIL:", str(error))

asyncio.run(main())
