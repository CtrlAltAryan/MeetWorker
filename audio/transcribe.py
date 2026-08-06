from faster_whisper import WhisperModel
from config import DEVICE_TYPE 

class Transcriber:
    def __init__(self):
        print("Loading Whisper model...")

        self.model = WhisperModel(
            "distil-large-v3",
            device=DEVICE_TYPE,
            compute_type="int8",
        )

        print("Model loaded!")

    def transcribe(self, audio_path: str) -> str:
        print("Transcribing...")

        segments, info = self.model.transcribe(
            audio_path,
            beam_size=5,
        )

        transcription = ""

        for segment in segments:
            transcription += segment.text + " "

        return transcription.strip()