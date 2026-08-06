from pathlib import Path
from datetime import datetime
import json

from config import MEET_CODE


class StorageManager:
    def __init__(self):
        self.timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        self.meeting_dir = (Path("meetings") /f"{self.timestamp}_{MEET_CODE}")
        

        self.meeting_dir.mkdir(parents=True, exist_ok=True)

        self.audio = self.meeting_dir / "meeting.wav"
        self.transcript = self.meeting_dir / "transcript.md"
        self.report = self.meeting_dir / "report.md"
        self.metadata = self.meeting_dir / "metadata.json"
        self.logs = self.meeting_dir / "logs.txt"

        self._create_metadata()

    def _create_metadata(self):
        metadata = {
            "meet_code": MEET_CODE,
            "created_at": self.timestamp,
            "audio": self.audio.name,
            "transcript": self.transcript.name,
            "report": self.report.name,
            "logs": self.logs.name,
        }

        with open(self.metadata, "w", encoding="utf-8") as file:
            json.dump(metadata, file, indent=4)

    def write_transcript(self, text: str):
        self.transcript.write_text(text, encoding="utf-8")

    def write_report(self, markdown: str):
        self.report.write_text(markdown, encoding="utf-8")