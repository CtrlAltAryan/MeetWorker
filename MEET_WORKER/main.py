from playwright.sync_api import sync_playwright
from config import PROFILE_PATH, MEET_CODE
from meet_join import ensure_camera_off, ensure_microphone_muted, join_meeting
from meet_leave import monitor_meeting
def main() -> None:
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

        # Wait until Meet loads
        page.wait_for_load_state("networkidle")

        ensure_microphone_muted(page)
        ensure_camera_off(page)

        join_meeting(page)

        print("Successfully joined the meeting. Monitoring for participants...")

        monitor_meeting(page)

        print("Left meeting.")


if __name__ == "__main__":
    main()

