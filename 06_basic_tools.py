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

@function_tool
def calculator(length:float, width:float) ->str:
    """Calculate the are of a rectangel"""
    area = length+width
    return f"Ares {length} x{width} = {area}"



async def main():
# Low temperature (0.1) = Very focused, consistent answers
    agent_focused = await Agent(
        name="Math Tutor",
        instructions="You are a precise math tutor.",
        model_settings=ModelSettings(temperature=0.1,
        max_tokens= 200),
        model=model
    )

    # High temperature (0.9) = More creative, varied responses
    agent_creative = await Agent(
        name="Story Writer",
        instructions="You are a creative storyteller.",
        model_settings=ModelSettings(temperature=0.9,
        max_tokens=700
        ),
        model=model
    )

    agent_none= await Agent(
        name="Calculate the area of a rectangle",
        instructions="You are a mathatics assiatnace, resolve angle relacted quires.",
        tools=[calculator],
        model_settings=ModelSettings(
            temperature=0.1,
            tool_choice="auto"
        ),
        model=model
    )

    # Example: ask both agents the same question
    question = "What is 12 divided by 4?"

    print("---- Math Tutor ----")

    result = Runner.run_sync(agent_focused, question)
    print(result.final_output)
    # print(agent_focused.run(question))   # Precise & step-by-step

    question="Write a short story about a cat."

    print("\n---- Story Writer ----")
    result = Runner.run_sync(agent_creative, question)
    # print(agent_creative.run("Write a short story about a dragon and a castle."))  # Creative & imaginative


    print(result.final_output)


    prompt="What is the are 5 and 2 of a rectangle?"

    auto= Runner.run_sync(agent_none, prompt)

    print(auto.final_output)


if __name__ == "__main__":
     asyncio(main())

# # 📦 Import Required Libraries
# import os
# from dotenv import load_dotenv

# from agents import (
#     Agent,                           # 🤖 Core agent class
#     Runner,                          # 🏃 Runs the agent
#     AsyncOpenAI,                     # 🌐 OpenAI-compatible async client
#     OpenAIChatCompletionsModel,     # 🧠 Chat model interface
#     function_tool,                   # 🛠️ Decorator to turn Python functions into tools
#     set_default_openai_client,      # ⚙️ (Optional) Set default OpenAI client
#     set_tracing_disabled,           # 🚫 Disable internal tracing/logging
# )



# # import os
# # from agents import Agent,OpenAIChatCompletionsModel,AsyncOpenAI,Runner,RunConfig,set_tracing_disabled, set_default_openai_api,set_default_openai_client,function_tool
# # from dotenv import load_dotenv


# load_dotenv()

# open_api_key = os.getenv("GEMINI_API_KEY")
# BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai/"

# set_tracing_disabled(disabled=True)

# external_client: AsyncOpenAI = AsyncOpenAI(
#     api_key=open_api_key,
#     base_url=BASE_URL,
#  )

# model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
#     model = "gemini-2.0-flash",
#     openai_client=external_client,
    
# )



# def add(a:int, b:int) ->int:
#     f"""Use this tool insted of self guessing(for math calculation)"""
#     return a+b

# agent:Agent = Agent(
#     name="Math Tutor",
#     instructions=(

#      "You are a helpful assistant. "
#         "Always use tools for math questions. Always follow DMAS rule (division, multiplication, addition, subtraction). "
#         "Explain answers clearly and briefly for beginners."
#     ),
#     model = model,
#      tools=[add]
# )

# prompt = " what is 2+3 = 5?"

# result = Runner.run_sync(agent, prompt)


# print(result)






























# # 📦 Import Required Libraries
# import os
# from dotenv import load_dotenv

# from agents import (
#     Agent,                           # 🤖 Core agent class
#     Runner,                          # 🏃 Runs the agent
#     AsyncOpenAI,                     # 🌐 OpenAI-compatible async client
#     OpenAIChatCompletionsModel,     # 🧠 Chat model interface
#     function_tool,                   # 🛠️ Decorator to turn Python functions into tools
#     set_default_openai_client,      # ⚙️ (Optional) Set default OpenAI client
#     set_tracing_disabled,           # 🚫 Disable internal tracing/logging
# )

# # 🌿 Load environment variables from .env file
# load_dotenv()

# # 🚫 Disable tracing for clean output (optional for beginners)
# set_tracing_disabled(disabled=True)

# # 🔐 1) Environment & Client Setup
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")  # 🔑 Get your API key from environment
# BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"  # 🌐 Gemini-compatible base URL (set this in .env file)

# # 🌐 Initialize the AsyncOpenAI-compatible client with Gemini details
# external_client: AsyncOpenAI = AsyncOpenAI(
#     api_key=GEMINI_API_KEY,
#     base_url=BASE_URL,
# )

# # 🧠 2) Model Initialization
# model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(
#     model="gemini-2.5-flash",        # ⚡ Fast Gemini model
#     openai_client=external_client
# )

# # 🛠️ 3) Define tools (functions wrapped for tool calling)
# @function_tool
# def multiply(a: int, b: int) -> int:
#     """🧮 Exact multiplication (use this instead of guessing math)."""
#     return a * b

# @function_tool
# def sum(a: int, b: int) -> int:
#     """➕ Exact addition (use this instead of guessing math)."""
#     return a - b

# # 🤖 4) Create agent and register tools
# agent: Agent = Agent(
#     name="Assistant",  # 🧑‍🏫 Agent's identity
#     instructions=(
#         "You are a helpful assistant. "
#         "Always use tools for math questions. Always follow DMAS rule (division, multiplication, addition, subtraction). "
#         "Explain answers clearly and briefly for beginners."
#     ),
#     model=model,
#     tools=[multiply, sum],  # 🛠️ Register tools here
# )

# # 🧪 5) Run the agent with a prompt (tool calling expected)
# prompt = "what is 19 + 23 * 2?"
# result = Runner.run_sync(agent, prompt)

# # 📤 Print the final result from the agent
# print("\n🤖 CALLING AGENT\n")
# print(result.final_output)