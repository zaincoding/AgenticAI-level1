import os
from agents import OpenAIChatCompletionsModel,Runner,RunConfig,AsyncOpenAI
from dotenv import load_dotenv

load_dotenv()

gemini_api_eky = os.getenv("GEMINI_API_KEY")

if not gemini_api_eky:
    raise ValueError("Gemini api key is not loaded.")


external_client = AsyncOpenAI(
    api_key=gemini_api_eky,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"

)

model=OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client

)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)

