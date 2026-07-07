import asyncio
import edge_tts

TEXT = "Hello, this is a test of Edge Text to Speech."

VOICE = "en-US-GuyNeural"

async def main():
    communicate = edge_tts.Communicate(TEXT, VOICE)
    await communicate.save("test.mp3")

asyncio.run(main())

print("Done!")