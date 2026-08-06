import subprocess
from pathlib import Path
from datetime import datetime
from config import MEET_CODE


class Recorder:
    def __init__(self , output_file):
        self.output_file = Path(output_file)
        self.process = None

    def start(self):
        print(f"Starting recording -> {self.output_file}")

        self.process = subprocess.Popen(
            [
                "ffmpeg",
                "-y",
                "-f",
                "pulse",
                "-i",
                "meeting_sink.monitor",
                str(self.output_file),
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

    def stop(self):
        if self.process:
            print("Stopping recording...")
            self.process.terminate()
            self.process.wait()

