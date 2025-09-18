import os
import asyncio
from dotenv import load_dotenv, find_dotenv
from dataclasses import dataclass
from agents import Agent, Runner, AsyncOpenAI, OpenAIChatCompletionsModel, set_tracing_disabled, function_tool, RunContextWrapper

_: bool = load_dotenv(find_dotenv())

gemini_api_key: str | None = os.environ.get("GEMINI_API_KEY")

# Tracing disabled
set_tracing_disabled(disabled=True)

# 1. Which LLM Service?
external_client: AsyncOpenAI = AsyncOpenAI(api_key=gemini_api_key, base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

# 2. Which LLM Model?
llm_model: OpenAIChatCompletionsModel = OpenAIChatCompletionsModel(model="gemini-2.5-flash", openai_client=external_client)

# Define your data structure
@dataclass
class PersonInfo:
    username: str
    age:str


@function_tool
async def calculate_birth_year(ctx:RunContextWrapper[PersonInfo])->str:
      print("""User Date of birth""")
      current_year = 2025
      birth_year= current_year - ctx.context.age
      return f"{ctx.context.username} was born in {birth_year}"


async def dynamic_instruction(ctx:RunContextWrapper[PersonInfo], agent:Agent):

    return f"User name {ctx.context.username}, {ctx.context.age}, if user ask\
        about birth year, call the 'calculate_birth_year' tool"

agent = Agent(
    name="InfoCollector",
    instructions=dynamic_instruction,
    tools=[calculate_birth_year],
    model=llm_model
)

async def main():
 # Create agent with structured output


    user_info = PersonInfo(username="Zain Khan", age=34)

    query= input("Ask me: " )
    # Test it
    result = await Runner.run(
        agent, input=query,  context=user_info
    )

# Now you get perfect structured data!
    print(result.final_output)    

if __name__ == "__main__":
    asyncio.run(main())
