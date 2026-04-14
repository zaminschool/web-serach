import os
from dotenv import load_dotenv
from tavily import TavilyClient
from search import parse_tavily_response, get_top_results

load_dotenv()

client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


def web_serach(query: str):
    response = client.search(query=query, search_depth="advanced")
    parsed = parse_tavily_response(response)
    top_results = get_top_results(parsed, limit=1)
    return top_results[0].get("snippet")
