from faster_whisper import WhisperModel

from config import (
    WHISPER_MODEL,
    WHISPER_LANGUAGE
)


class SpeechToText:

    def __init__(self):

        print("Loading Faster-Whisper...")

        self.model = WhisperModel(
            WHISPER_MODEL,
            device="cpu",
            compute_type="int8"
        )

        print("Faster-Whisper loaded.\n")

    def transcribe(self, audio_file):

        segments, info = self.model.transcribe(
            audio_file,
            language=WHISPER_LANGUAGE,
            beam_size=5,
            vad_filter=True
        )

        text = " ".join(
            segment.text
            for segment in segments
        ).strip()

        print(f"📝 User : {text}")

        return text