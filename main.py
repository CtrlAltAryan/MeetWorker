from playwright.sync_api import sync_playwright


from config import PROFILE_PATH, MEET_CODE
from MEET_WORKER.meet_join import ensure_camera_off,ensure_microphone_muted,join_meeting
from MEET_WORKER.meet_leave import monitor_meeting
from audio.audio import Recorder
from storage.manager import StorageManager
from audio.transcribe import Transcriber
from llm.client import LLM
def main():
    
    
    storage = StorageManager()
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

        page.goto(f"https://meet.google.com/{MEET_CODE}")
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
