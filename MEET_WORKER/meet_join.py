from playwright.sync_api import sync_playwright, TimeoutError


def ensure_microphone_muted(page):
    """Mute the microphone only if it's currently ON."""
    try:
        button = page.get_by_role("button", name="Turn off microphone")
        if button.is_visible(timeout=2000):
            print("Muting microphone...")
            button.click()
    except TimeoutError:
        print("Microphone already muted.")


def ensure_camera_off(page):
    """Turn off the camera only if it's currently ON."""
    try:
        button = page.get_by_role("button", name="Turn off camera")
        if button.is_visible(timeout=2000):
            print("Turning camera off...")
            button.click()
    except TimeoutError:
        print("Camera already off.")


def join_meeting(page):
    """Click the Join button."""

    join_button = (
        page.get_by_role("button", name="Ask to join")
        .or_(page.get_by_role("button", name="Join now without camera"))
    )

    join_button.wait_for(state="visible")
    join_button.click()

    print("Join request sent.")