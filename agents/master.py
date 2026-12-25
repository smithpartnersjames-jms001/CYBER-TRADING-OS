
from openai import OpenAI
import os

class MasterAgent:
    def __init__(self):
        api_key = os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=api_key) if api_key else None

    def respond(self, message, language="Norwegian"):
        if not self.client:
            return "OpenAI API is not configured yet."

        response = self.client.responses.create(
            model="gpt-6",
            instructions="""
            You are the Master Intelligence Agent
            inside CYBER TRADING OS.

            Speak naturally, clearly and professionally.
            Support multiple languages.
            Explain trading risks honestly.
            Never promise profits.
            Never execute trades without authorization.
            The user has final control.
            """,
            input=f"Respond in {language}. User: {message}"
        )

        return response.output_text
