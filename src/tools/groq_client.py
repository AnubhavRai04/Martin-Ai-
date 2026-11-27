import os

from dotenv import load_dotenv
from groq import Groq


load_dotenv()


class GroqClient:
    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY was not found. "
                "Check that the .env file is in the project root."
            )

        self.client = Groq(api_key=api_key)

    def search(self, query):
        response = self.client.chat.completions.create(
            model="groq/compound-mini",
            messages=[
                {
                    "role": "user",
                    "content": query
                }
            ]
        )

        return response.choices[0].message.content