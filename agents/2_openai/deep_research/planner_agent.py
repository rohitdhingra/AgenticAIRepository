from pydantic import BaseModel, Field
from agents import Agent,set_tracing_disabled,OpenAIChatCompletionsModel
import os
from dotenv import load_dotenv
from openai import AsyncOpenAI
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
HOW_MANY_SEARCHES = int(os.getenv("HOW_MANY_SEARCHES", 5))


INSTRUCTIONS = f"""
You are a research assistant. Given a user query, come up with a set of web searches
to perform to best answer the query. Output {HOW_MANY_SEARCHES} terms to query for.
""" 

class WebSearchItem(BaseModel):
    reason: str = Field(description="Your reasoning for why this search is important to the query.")
    query: str = Field(description="The search term to use for the web search.")


class WebSearchPlan(BaseModel):
    searches: list[WebSearchItem] = Field(description="A list of web searches to perform to best answer the query.")
    
planner_agent = Agent(name="Planner Agent", instructions=INSTRUCTIONS, model=MODEL_NAME, output_type=WebSearchPlan)