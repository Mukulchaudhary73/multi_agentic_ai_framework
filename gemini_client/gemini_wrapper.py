import os
from dotenv import load_dotenv
from autogen_core import FunctionCall
from google import genai
import json

load_dotenv()

class GeminiModelClient:
    def __init__(self):

        self.model = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    async def create(self, messages, tools=None, cancellation_token=None):
        # Convert messages to prompt
        prompt = "\n".join([msg['content'] if isinstance(msg, dict) else str(msg) for msg in messages])
        response = self.model.models.generate_content(model="gemini-2.5-flash",contents=prompt)
        text_response = response.text.strip()

        try:
            parsed = json.loads(text_response)
            if isinstance(parsed, list) and all("name" in p and "arguments" in p for p in parsed):
                content = [
                    FunctionCall(
                        name=p["name"],
                        arguments=p["arguments"],
                        id=str(i)  # or use uuid if needed
                    ) for i, p in enumerate(parsed)
                ]
            else:
                content = text_response
        except Exception:
            content = text_response

        return type("LLMResult", (), {"content": content})()