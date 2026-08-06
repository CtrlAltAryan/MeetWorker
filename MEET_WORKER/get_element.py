from playwright.sync_api import sync_playwright
from config import PROFILE_PATH, MEET_CODE

with sync_playwright() as p:
    context = p.chromium.launch_persistent_context(
        "./profiles/google",
        headless=False
    )

    page = context.pages[0]
    page.goto(f"https://meet.google.com/{MEET_CODE}")

    page.pause()


