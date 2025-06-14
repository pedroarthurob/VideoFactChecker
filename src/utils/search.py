import getpass
import os
from langchain_tavily import TavilySearch
from langchain_core.language_models import BaseLanguageModel
from prompts import *

def search(llm: BaseLanguageModel, query: str, max_results: int = 1) -> dict:
    """
    Search for news articles.

    Args:
        query: The search query.
        max_results: The maximum number of results to return.

    Returns:
        The search results.
    """
    tool = TavilySearch(
        max_results=max_results,
        topic="news",
        include_raw_content=True,
    )
    results = []
    search_results = tool.invoke({"query": query})

    for result in tool.invoke({"query": query})['results']:
        raw_content = result.get("raw_content", "")
        results.append(llm.invoke(SUMMARY_PROMPT.format(raw_content)))

    return results