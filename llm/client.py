from google import genai
from config import GEMINI_API_KEY
from llm.Prompts import MEETING_PROMPT



class LLM:

    def __init__(self):
        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

    def summarize(self, transcript: str):

        prompt = f"""
{MEETING_PROMPT}

Meeting Transcript

{transcript}
"""

        response = self.client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )

        return response.text