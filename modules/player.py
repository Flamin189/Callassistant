from playsound import playsound


class AudioPlayer:

    def __init__(self):
        pass

    def play(self, audio_file):

        print("\n🔊 Playing response...\n")

        playsound(audio_file)

        print("✅ Playback finished.\n")