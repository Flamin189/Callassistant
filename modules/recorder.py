import time
import numpy as np
import sounddevice as sd
import soundfile as sf

from config import (
    SAMPLE_RATE,
    CHANNELS,
    INPUT_AUDIO,
    SILENCE_DURATION,
    SILENCE_THRESHOLD,
    MAX_RECORD_SECONDS,
    CHUNK_DURATION
)


def record_audio():

    print("\nListening...")

    chunk_samples = int(
        SAMPLE_RATE * CHUNK_DURATION
    )

    audio_buffer = []

    silence_start = None

    speech_detected = False

    recording_start = time.time()

    while True:

        chunk = sd.rec(
            chunk_samples,
            samplerate=SAMPLE_RATE,
            channels=CHANNELS,
            dtype="float32"
        )

        sd.wait()

        audio_buffer.append(chunk)

        volume = np.sqrt(
            np.mean(chunk ** 2)
        )

        # ----------------------------------------
        # Speech Detection
        # ----------------------------------------

        if volume > SILENCE_THRESHOLD:

            if not speech_detected:

                print("🎤 Speech detected...")

            speech_detected = True

            silence_start = None

        else:

            if speech_detected:

                if silence_start is None:

                    silence_start = time.time()

                elif (
                    time.time() - silence_start
                    >= SILENCE_DURATION
                ):

                    print("Silence detected.")
                    break

        # ----------------------------------------
        # Safety Timeout
        # ----------------------------------------

        if (
            time.time() - recording_start
            >= MAX_RECORD_SECONDS
        ):

            print("Maximum recording time reached.")
            break

    audio = np.concatenate(
        audio_buffer,
        axis=0
    )

    sf.write(
        INPUT_AUDIO,
        audio,
        SAMPLE_RATE
    )

    print(f"✅ Audio saved to {INPUT_AUDIO}")

    return INPUT_AUDIO