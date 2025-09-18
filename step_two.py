# main.py
from agents import Agent, ModelSettings, Runner,set_tracing_disabled,AsyncOpenAI,OpenAIChatCompletionsModel,function_tool
from dotenv import load_dotenv
import os
import asyncio

load_dotenv()

set_tracing_disabled(disabled=True)

openai_api_key = os.getenv("GEMINI_API_KEY")
if not openai_api_key:
    raise ValueError("Api key is not loaded")

BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai/"


external_client = AsyncOpenAI(
    api_key=openai_api_key,
    base_url=BASE_URL,
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.5-flash",
    openai_client=external_client
)

def cal_culate(length:float=5.0, width:float=2.0) ->str:
       area= length * width   
       return f"Area: {length} x {width} = {area}"

@function_tool
def karma(length: float=5.0, width: float=2.0) ->str:
    """Calculate the are of a rectangel"""

    return cal_culate(length,width)

import asyncio

async def main():
    agent_none = Agent(
        name="Calculate the area of a rectangle",
        instructions="You are a mathematics assistant, resolve rectangle related queries.",
        tools=[karma],
        model_settings=ModelSettings(
            tool_choice="required"
        ),
        model=model
    )

    prompt = "To calculate the area of a rectangle, use the tool not LLm?"

    result = await Runner.run(agent_none, prompt)

    print(result.final_output)



if __name__ == "__main__":
    asyncio.run(main())
