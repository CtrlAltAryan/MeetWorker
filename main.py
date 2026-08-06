from playwright.sync_api import sync_playwright
import re
import sys


from config import PROFILE_PATH
from MEET_WORKER.meet_join import ensure_camera_off,ensure_microphone_muted,join_meeting
from MEET_WORKER.meet_leave import monitor_meeting
from audio.audio import Recorder
from storage.manager import StorageManager
from audio.transcribe import Transcriber
from llm.client import LLM


def validate_meet_code(code: str) -> bool:
    """
    Validate Google Meet code format: xxx-xxxx-xxx
    Returns True if valid, False otherwise.
    """
    pattern = r'^[a-z]{3}-[a-z]{4}-[a-z]{3}$'
    return bool(re.match(pattern, code))


def get_meet_code() -> str:
    """
    Prompt user for Google Meet code and validate it.
    Returns the validated meet code or exits if invalid.
    """
    print("Enter Google Meet code (format: xxx-xxxx-xxx):")
    meet_code = input("> ").strip()
    
    if not meet_code:
        print("Error: Meet code cannot be empty.")
        sys.exit(1)
    
    if not validate_meet_code(meet_code):
        print(f"Error: Invalid meet code format '{meet_code}'.")
        print("Expected format: xxx-xxxx-xxx (e.g., abc-defg-hij)")
        sys.exit(1)
    
    return meet_code


def main():
    meet_code = get_meet_code()
    print(f"Using meet code: {meet_code}\n")
    
    storage = StorageManager(meet_code)
    recorder = Recorder(storage.audio)
    llm = LLM()

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=PROFILE_PATH,
            headless=False,
            permissions=["camera", "microphone"],
            args=[
                "--use-fake-ui-for-media-stream",
                "--disable-dev-shm-usage",
            ],
        )

        page = context.pages[0] if context.pages else context.new_page()

        page.goto(f"https://meet.google.com/{meet_code}")
        page.wait_for_load_state("networkidle")

        ensure_microphone_muted(page)
        ensure_camera_off(page)

        join_meeting(page)

        print("Joined meeting.")

        recorder.start()

        try:
            monitor_meeting(page)
        finally:
            recorder.stop()
            context.close()

        print(f"Meeting saved to: {storage.meeting_dir}")
        print("Meeting finished.")
        #transcipt
        transcriber = Transcriber()
        transcript = transcriber.transcribe(storage.audio)
        storage.write_transcript(transcript)
        print("Transcript saved.")
        report =llm.summarize(transcript)
        storage.write_report(report)
        print(f"Meeting saved to: {storage.meeting_dir}")
        print("Report saved.")
        


if __name__ == "__main__":
    main()
