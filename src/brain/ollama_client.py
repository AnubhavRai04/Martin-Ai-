
import requests

from config.settings import (
    MODEL,
    OLLAMA_URL,
    TEMPERATURE,
    MAX_TOKENS,
    THINKING,
)


class OllamaClient:

    def __init__(self):
        self.url = OLLAMA_URL
        self.model = MODEL
        self.timeout = 120

    def generate(self, prompt):

        # Support both ordinary prompts and structured chat messages.
        if isinstance(prompt, str):
            messages = [
                {
                    "role": "user",
                    "content": prompt
                }
            ]

        elif isinstance(prompt, list):
            messages = prompt

        else:
            raise TypeError(
                "Prompt must be a string or a list of messages."
            )

        try:
            response = requests.post(
                self.url,
                json={
                    "model": self.model,
                    "messages": messages,
                    "stream": False,
                    "think": THINKING,
                    "options": {
                        "temperature": TEMPERATURE,
                        "num_predict": MAX_TOKENS
                    }
                },
                timeout=self.timeout
            )

            response.raise_for_status()

            data = response.json()

            message = data.get("message", {})
            content = message.get("content", "")

            if not content.strip():
                return "I couldn't generate a response."

            return content.strip()

        except requests.exceptions.Timeout:
            return "The AI model took too long to respond."

        except requests.exceptions.ConnectionError:
            return "I couldn't connect to Ollama."

        except requests.exceptions.HTTPError as error:
            return f"Ollama HTTP error: {error}"

        except requests.exceptions.RequestException as error:
            return f"Ollama request failed: {error}"
