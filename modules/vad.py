import time
import numpy as np
import soundfile as sf

from config import (
    SAMPLE_RATE,
    INPUT_AUDIO,
    SILENCE_THRESHOLD,
    SILENCE_DURATION,
    MAX_RECORD_SECONDS
)


class VoiceActivityDetector:

    def __init__(self):

        self.reset()

    def reset(self):

        self.frames = []

        self.speech_started = False

        self.silence_start = None

        self.record_start = None

    def process(self, chunk):

        volume = np.sqrt(np.mean(chunk ** 2))

        # ----------------------------------------
        # Wait for speech
        # ----------------------------------------

        if not self.speech_started:

            if volume > SILENCE_THRESHOLD:

                print("\n🎤 Speech detected...")

                self.speech_started = True

                self.record_start = time.time()

                self.frames.append(chunk)

            return None

        # ----------------------------------------
        # Already speaking
        # ----------------------------------------

        self.frames.append(chunk)

        if volume > SILENCE_THRESHOLD:

            self.silence_start = None

        else:

            if self.silence_start is None:

                self.silence_start = time.time()

            elif (
                time.time() - self.silence_start
                >= SILENCE_DURATION
            ):

                return self.finish()

        # ----------------------------------------
        # Safety timeout
        # ----------------------------------------

        if (
            time.time() - self.record_start
            >= MAX_RECORD_SECONDS
        ):

            return self.finish()

        return None

    def finish(self):

        audio = np.concatenate(
            self.frames,
            axis=0
        )

        sf.write(
            INPUT_AUDIO,
            audio,
            SAMPLE_RATE
        )

        print("✅ Speech captured\n")

        self.reset()

        return INPUT_AUDIO