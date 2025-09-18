import asyncio
from dataclasses import dataclass
from agents import Agent, RunContextWrapper,function_tool,set_tracing_disabled,AsyncOpenAI,OpenAIChatCompletionsModel,Runner,ModelSettings
import os 
from dotenv import load_dotenv

load_dotenv()

gemini_api_key = os.getenv("GEMINI_API_KEY")

BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai/"

set_tracing_disabled(disabled=True)


external_client = AsyncOpenAI(
    timeout=60.0,
    api_key=gemini_api_key,
    base_url=BASE_URL,
)

model=OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)