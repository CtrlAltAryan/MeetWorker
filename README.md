# MeetWorker

An automated Google Meet bot that joins meetings, records audio, transcribes conversations, and generates AI-powered meeting summaries.

## Features

- **Automated Meeting Join**: Automatically joins Google Meet sessions with camera and microphone disabled
- **Audio Recording**: Records meeting audio using PulseAudio virtual sink
- **Speech-to-Text**: Transcribes audio using Whisper AI (distil-large-v3 model)
- **AI Summarization**: Generates structured meeting notes with key points, decisions, and action items using Google Gemini
- **Smart Exit**: Automatically leaves when all participants have exited
- **Organized Storage**: Saves recordings, transcripts, and reports in timestamped folders

## Prerequisites

- Python 3.8+
- Linux OS (tested on Ubuntu/Debian-based systems)
- PulseAudio
- FFmpeg
- Google Account

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd MeetWorker
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install playwright faster-whisper google-generativeai
   playwright install chromium
   ```

4. **Install system dependencies**
   ```bash
   sudo apt-get install ffmpeg pulseaudio
   ```

5. **Set up environment variables**
   ```bash
   export GEMINI_API_KEY="your_gemini_api_key_here"
   ```

## Configuration

Edit `config.py` to set your preferences:

```python
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # Required
PROFILE_PATH = "./profiles/google"              # Browser profile directory
DEVICE_TYPE = "cpu"                             # Use "cuda" for GPU acceleration
```

The Google Meet code will be requested at runtime when you start the bot.

## Setup

Run the setup script to configure the system and authenticate with Google:

```bash
python setup.py
```

This will:
- Create necessary directories (`profiles/google`, `meetings`)
- Set up a PulseAudio virtual sink (`meeting_sink`)
- Open a browser for Google account authentication

**Important**: Log into your Google account when prompted and press Enter to continue.

## Usage

1. **Run the bot**:
   ```bash
   python main.py
   ```

2. **Enter the Google Meet code** when prompted:
   ```
   Enter Google Meet code (format: xxx-xxxx-xxx):
   > abc-defg-hij
   ```

3. **The bot will**:
   - Validate the meeting code format
   - Join the Google Meet session
   - Mute microphone and disable camera
   - Start recording audio
   - Monitor the meeting
   - Leave automatically when everyone else exits
   - Transcribe the audio
   - Generate an AI summary report

4. **Access your meeting data**:
   All meeting files are saved in `meetings/YYYY-MM-DD_HH-MM-SS_<meet-code>/`:
   - `meeting.wav` - Audio recording
   - `transcript.md` - Full transcription
   - `report.md` - AI-generated summary
   - `metadata.json` - Meeting metadata
   - `logs.txt` - System logs

## Project Structure

```
MeetWorker/
├── main.py                 # Main entry point
├── config.py               # Configuration settings
├── setup.py                # Initial setup script
├── MEET_WORKER/
│   ├── meet_join.py        # Meeting join logic
│   ├── meet_leave.py       # Meeting exit monitoring
│   └── get_element.py      # UI element helpers
├── audio/
│   ├── audio.py            # Audio recording
│   └── transcribe.py       # Whisper transcription
├── llm/
│   ├── client.py           # Gemini AI client
│   └── Prompts.py          # AI prompt templates
├── storage/
│   └── manager.py          # File and metadata management
├── profiles/               # Browser profile data (gitignored)
└── meetings/               # Recorded meetings (gitignored)
```

## How It Works

1. **Browser Automation**: Uses Playwright to control Chromium with a persistent profile
2. **Audio Capture**: FFmpeg records from a PulseAudio virtual sink that captures system audio
3. **Meeting Control**: Monitors DOM elements to detect when participants leave
4. **Transcription**: Uses faster-whisper (optimized Whisper implementation) for offline transcription
5. **Summarization**: Sends transcript to Google Gemini for structured note generation

## Generated Report Format

The AI-generated report includes:
- Meeting Summary
- Key Discussion Points
- Decisions Made
- Action Items (with owner and deadline tracking)
- Questions Raised
- Important Details
- Open Issues
- Chronological Flow

## Troubleshooting

### Audio not recording
- Verify PulseAudio is running: `pactl list short sinks`
- Check if `meeting_sink` exists
- Re-run `setup.py` to recreate the virtual sink

### Browser automation fails
- Ensure Playwright is properly installed: `playwright install chromium`
- Check browser profile permissions in `./profiles/google`
- Try deleting the profile and re-authenticating

### Transcription is slow
- Set `DEVICE_TYPE = "cuda"` in `config.py` if you have an NVIDIA GPU
- Consider using a smaller Whisper model for faster processing

### Meeting not joining automatically
- Verify the meet code format is correct (xxx-xxxx-xxx)
- Check if you need host approval to join
- Ensure Google account is authenticated in the browser profile

### Invalid meet code error
- Ensure the code follows the format: xxx-xxxx-xxx (e.g., abc-defg-hij)
- All letters should be lowercase
- Check for typos or extra spaces

## Security Notes

⚠️ **Important**: 
- Store your `GEMINI_API_KEY` as an environment variable, never hardcode it
- The `.gitignore` file already excludes sensitive directories like `profiles/` and `.env` files
- Never commit credentials or API keys to version control
- Consider adding `config.py` to `.gitignore` if you add any sensitive configuration

## Dependencies

- **playwright**: Browser automation
- **faster-whisper**: Speech-to-text transcription
- **google-generativeai**: AI-powered summarization
- **ffmpeg**: Audio recording
- **pulseaudio**: Virtual audio sink

## Contributing

Contributions are welcome! Please open an issue or submit a pull request.

## Disclaimer

This tool is for personal use only. Ensure you have permission to record meetings and comply with local laws regarding recording conversations. Always inform participants that the meeting is being recorded.

