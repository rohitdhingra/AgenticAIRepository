from agents import Agent, function_tool, ModelSettings,OpenAIChatCompletionsModel,set_tracing_disabled
from messenger import send_email, push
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
USE_EMAIL = os.getenv("USE_EMAIL", "true").lower() == "true"

settings = ModelSettings(tool_choice="required")

@function_tool
def send_email_tool(subject: str, text_body: str, html_body: str) -> str:
    """
    Send out an email with the given subject and body
    
    Args:
        subject: The subject of the email
        text_body: The body of the email as plain text
        html_body: The HTML body of the email
    """
    if USE_EMAIL:
        send_email(subject, text_body, html_body)
    else:
        push(f"Subject: {subject}\n\n{text_body}")
    return "Email sent successfully"


INSTRUCTIONS = """
You are provided with a detailed report. Use your tool to send an email, converting the report into
a clean, well presented HTML email with an appropriate subject line.
"""

email_agent = Agent(name="Email Agent", instructions=INSTRUCTIONS, tools=[send_email_tool], model=MODEL_NAME, model_settings=settings)