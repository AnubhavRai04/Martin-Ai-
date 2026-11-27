
import os

from dotenv import load_dotenv
from tavily import TavilyClient


load_dotenv()


class WebSearch:

    def __init__(self):

        api_key = os.getenv("TAVILY_API_KEY")

        if not api_key:
            raise ValueError(
                "TAVILY_API_KEY was not found. "
                "Check the .env file in the project root."
            )

        self.client = TavilyClient(api_key=api_key)

    def search(self, query):

        try:
            response = self.client.search(
                query=query,
                search_depth="basic",
                max_results=5
            )

            clean_results = []

            for result in response.get("results", []):

                title = result.get("title", "")
                url = result.get("url", "")
                content = result.get("content", "")

                if not content:
                    continue

                clean_results.append({
                    "title": title,
                    "url": url,
                    "content": content
                })

            return clean_results

        except Exception as error:

            print(f"[WEB ERROR] {error}")

            return []
