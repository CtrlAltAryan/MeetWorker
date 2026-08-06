from pathlib import Path
import subprocess

from config import PROFILE_PATH



Path("profiles/google").mkdir(parents=True, exist_ok=True)
Path("meetings").mkdir(exist_ok=True)





result = subprocess.run(["pactl", "list", "short", "sinks"],capture_output=True,text=True,)

if "meeting_sink" not in result.stdout:
    subprocess.run([
        "pactl",
        "load-module",
        "module-null-sink",
        "sink_name=meeting_sink",
        "sink_properties=device.description=MeetingSink",
    ], check=True)

print("✓ MeetingSink ready")


from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    context = p.chromium.launch_persistent_context(
        user_data_dir= PROFILE_PATH,
        headless=False,
        args=[
            "--disable-blink-features=AutomationControlled",
            "--no-first-run",
            "--no-default-browser-check",
        ],
    )


    page = context.new_page()
    page.goto("https://accounts.google.com")

    input("Log into Google, then press Enter...")

    context.close()