import os

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY environment variable not set")

MEET_CODE = "bkfodrizbx"          # Example: abc-defg-hij
PROFILE_PATH = "./profiles/google"



DEVICE_TYPE = "cpu"  # or "cuda" for GPU acceleration

Email_id = "meetworknayra@gmail.com"
Password = "Meetwork@nayra12"
