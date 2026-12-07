import os
import json
from agents import Agent, function_tool, ModelSettings,OpenAIChatCompletionsModel,set_tracing_disabled
from dotenv import load_dotenv

from openai import AsyncOpenAI
from ddgs import DDGS

load_dotenv(override=True)

set_tracing_disabled(True)

# 1. Point the OpenAI client to your local Ollama instance
ollama_client = AsyncOpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Required by the SDK, though Ollama ignores the value
)

# 2. Wrap the Ollama model using OpenAIChatCompletionsModel
MODEL_NAME = OpenAIChatCompletionsModel(
    model="llama3.2",  # Replace with any model you have pulled in Ollama
    openai_client=ollama_client,
)

# MODEL_NAME = os.getenv("DEFAULT_MODEL_NAME", "gpt-5.4-mini")

INSTRUCTIONS = """
You are a research assistant. Given a search term, you search the web for that term and 
produce a concise summary of the results. The summary must 2-3 paragraphs and less than 300 words.
Capture the main points and be succinct. Reply only with the summary.
"""

settings = ModelSettings(tool_choice="required")

@function_tool
def web_search(query: str, max_results: int = 5) -> str:
    """Search the web for current information, news, or facts using DuckDuckGo.

    Args:
        query: The search terms to look up.
        max_results: Maximum number of search results to return (default is 5).
    """
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        
        if not results:
            return "No search results found."
        
        # Return structured JSON so the model can easily parse titles, URLs, and snippets
        return json.dumps(results, indent=2)
    except Exception as e:
        return f"Search failed with error: {str(e)}"

tools = [web_search]

search_agent = Agent(name="Search Agent", instructions=INSTRUCTIONS, tools=tools, model=MODEL_NAME, model_settings=settings)