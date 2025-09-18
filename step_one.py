import os
from agents import Agent,AsyncOpenAI, Runner, OpenAIChatCompletionsModel,ModelSettings,function_tool,set_tracing_disabled,RunConfig

from dotenv import load_dotenv

load_dotenv()

set_tracing_disabled(disabled=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
BASE_URL="https://generativelanguage.googleapis.com/v1beta/openai/"


# external_cleint = AsyncOpenAI(
#     api_key=gemini_api_eky,
#     base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
# )


external_client: AsyncOpenAI = AsyncOpenAI(api_key=GEMINI_API_KEY, base_url=BASE_URL)


model = OpenAIChatCompletionsModel(

    model="gemini-2.5-flash",
    openai_client=external_client,
)

# config = RunConfig(
#     model=model,
#     model_provider= external_client,
#     tracing_disabled=True
# )

# agent =Agent(
#     name="Math Tutot",
#     instructions="You are a math tutor. Resolve math related quries",
#     model_settings = ModelSettings(
#          temperature=0.9,
#          max_tokens=200
#     ),
#     model=model

    

# )

@function_tool
def calculator(a:int, b:int):
    """This is a calculator tool"""
    return f"a + b = {a +b}"

@function_tool
def weather_tool(city):
    """This is a weather tool """
    return f"The weather of the {city} is: "


# Agent can decide when to use tools (default)
agent_auto = Agent(
    name="Smart Assistant",
    tools=[calculator, weather_tool],
    model_settings=ModelSettings(tool_choice="auto")
)

# Agent MUST use a tool (even if not needed)
agent_required = Agent(
    name="Tool User",
    tools=[calculator, weather_tool],
    model_settings=ModelSettings(tool_choice="required"),
    model=model
)

# Agent CANNOT use tools (chat only)
agent_no_tools = Agent(
    name="Chat Only",
    tools=[calculator, weather_tool],
    model_settings=ModelSettings(tool_choice="none"),
    model=model
)


question="Add twonumbers 5 and 9"
print("\nCalculator")
result = Runner.run_sync(agent_required, question)

question="What is the weather of Karachi?"


print("\nWeather")
result = Runner.run_sync(agent_no_tools, question)



print(result)