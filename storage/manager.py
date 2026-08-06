from pathlib import Path
from datetime import datetime
import json


class StorageManager:
    def __init__(self, meet_code: str):
        self.meet_code = meet_code
        self.timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

        self.meeting_dir = (Path("meetings") /f"{self.timestamp}_{self.meet_code}")
        

        self.meeting_dir.mkdir(parents=True, exist_ok=True)

        self.audio = self.meeting_dir / "meeting.wav"
        self.transcript = self.meeting_dir / "transcript.md"
        self.report = self.meeting_dir / "report.md"
        self.metadata = self.meeting_dir / "metadata.json"
        self.logs = self.meeting_dir / "logs.txt"

        self._create_metadata()

    def _create_metadata(self):
        metadata = {
            "meet_code": self.meet_code,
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