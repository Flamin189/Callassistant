import queue
import sounddevice as sd


class AudioStream:

    def __init__(

        self,

        samplerate,

        channels,

        blocksize

    ):

        self.q = queue.Queue()

        self.stream = sd.InputStream(

            samplerate=samplerate,

            channels=channels,

            blocksize=blocksize,

            dtype="float32",

            callback=self.callback

        )

    def callback(

        self,

        indata,

        frames,

        time,

        status

    ):

        self.q.put(

            indata.copy()

        )

    def start(self):

        print("Listening...")

        self.stream.start()

    def stop(self):

        self.stream.stop()

        self.stream.close()

    def read(self):

        return self.q.get()