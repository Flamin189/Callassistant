from modules.audio_stream import AudioStream
from modules.vad import VoiceActivityDetector
import time
from modules.stt import SpeechToText
from modules.llm import LLM
from modules.tts import TextToSpeech
from modules.player import AudioPlayer

from config import (
    SAMPLE_RATE,
    CHANNELS,
    CHUNK_SIZE
)


def main():

    print("\n========================================")
    print("      AI Voice Assistant")
    print("========================================\n")

    print("Loading modules...\n")

    # ----------------------------------------
    # AI Modules
    # ----------------------------------------

    stt = SpeechToText()

    llm = LLM()

    tts = TextToSpeech()

    player = AudioPlayer()

    session_id = llm.session_manager.create_session()

    # ----------------------------------------
    # Audio Stream
    # ----------------------------------------

    stream = AudioStream(

        samplerate=SAMPLE_RATE,

        channels=CHANNELS,

        blocksize=CHUNK_SIZE

    )

    vad = VoiceActivityDetector()

    stream.start()

    print("\nAssistant Ready.\n")

    print("Speak whenever you want.")

    print("The microphone is always listening.\n")

    print("----------------------------------------")

    try:

        while True:

            # ----------------------------------------
            # Read Audio
            # ----------------------------------------

            chunk = stream.read()

            # ----------------------------------------
            # Voice Activity Detection
            # ----------------------------------------

            audio_file = vad.process(chunk)

            if audio_file is None:

                continue

            # ----------------------------------------
            # Speech To Text
            # ----------------------------------------

            # user_text = stt.transcribe(audio_file)
            
            start = time.time()
            user_text = stt.transcribe(audio_file)
            print(f"Whisper : {time.time()-start:.2f}s")            

            if not user_text:

                continue

            print(f"\nYou : {user_text}")

            if user_text.lower() in [

                "exit",

                "quit",

                "bye"

            ]:

                print("\nGoodbye!")

                break

            # ----------------------------------------
            # LLM
            # ----------------------------------------

            print("\nThinking...")

            # ai_response = llm.generate(

            #     session_id,

            #     user_text

            # )
            
            start = time.time()
            ai_response = llm.generate(
                session_id,
                user_text
            )
            print(f"Gemma : {time.time()-start:.2f}s")           

            print(f"\nAI : {ai_response}")

            # ----------------------------------------
            # Text To Speech
            # ----------------------------------------

            # output_audio = tts.speak(

            #     ai_response

            # )
            
            start = time.time()
            output_audio = tts.speak(ai_response)
            print(f"TTS : {time.time()-start:.2f}s")            

            # ----------------------------------------
            # Playback
            # ----------------------------------------

            player.play(

                output_audio

            )

            print("\nListening again...")

            print("----------------------------------------")

    except KeyboardInterrupt:

        print("\nStopping Assistant...")

    finally:

        stream.stop()


if __name__ == "__main__":

    main()