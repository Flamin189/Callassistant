import os
import uuid
import asyncio
import subprocess

import edge_tts

from config import AUDIO_DIR


class TextToSpeech:

    def __init__(self):

        # Indian Male Voice
        self.voice = "en-IN-PrabhatNeural"

        # Other good voices:
        # en-IN-NeerjaNeural
        # en-US-GuyNeural
        # en-US-AriaNeural

    async def _generate(self, text, mp3_file):

        communicate = edge_tts.Communicate(
            text=text,
            voice=self.voice
        )

        await communicate.save(mp3_file)

    def speak(self, text):

        print("\nGenerating speech...")

        uid = uuid.uuid4().hex

        mp3_file = os.path.join(
            AUDIO_DIR,
            uid + ".mp3"
        )

        wav_file = os.path.join(
            AUDIO_DIR,
            uid + ".wav"
        )

        asyncio.run(

            self._generate(

                text,

                mp3_file

            )

        )

        # Convert MP3 → WAV
        subprocess.run(

            [

                "ffmpeg",

                "-y",

                "-i",

                mp3_file,

                "-acodec",

                "pcm_s16le",

                "-ar",

                "8000",

                "-ac",

                "1",

                wav_file

            ],

            stdout=subprocess.DEVNULL,

            stderr=subprocess.DEVNULL

        )

        # Delete MP3

        if os.path.exists(mp3_file):

            os.remove(mp3_file)

        print(f"✅ Speech saved to {wav_file}")

        return wav_file