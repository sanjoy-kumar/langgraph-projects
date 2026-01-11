from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

client = TavilyClient(api_key=TAVILY_API_KEY)


def web_search(query: str) -> list[str]:
    response = client.search(
        query=query,
        max_results=5
    )

    return [result["content"] for result in response["results"]]
