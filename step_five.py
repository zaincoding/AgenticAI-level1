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

@dataclass
class UserContext:
    username: str
    student:str
    email: str | None = None


@function_tool
async def search(ctx:RunContextWrapper[UserContext], query:str)->str:
    import time
    time.sleep(30)
    return "No data found."


async def special_prompt(special_context:RunContextWrapper[UserContext], agent:Agent,)->str:

    return f"A help full assistant{special_context.context.username}\nAgent: {agent.name}\nExperties {special_context.context.student}"

math_agent = Agent(
name="Boby",
instructions = special_prompt,
tools=[search],
model=llm_model
)


async def main():
   
    query = input("Ask me: ")
   
    user_ctx = UserContext(username="Zain Khan", student="Science", email="ZainJee@email.com")

    result = await Runner.run(math_agent, input=query, context=user_ctx)

    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())






















# @function_tool()
# async def search(local_context: RunContextWrapper[UserContext], query: str) -> str:
#     import time
#     time.sleep(30)  # Simulating a delay for the search operation
#     return "No results found."

# async def special_prompt(special_context: RunContextWrapper[UserContext], agent: Agent) -> str:
#     # who is user?
#     # which agent
#     print(f"\nUser: {special_context.context},\n Agent: {agent.instructions}\n")
#     return f"You are a math expert. User: {special_context.context.username}, Agent: {agent.name}. Please assist with math-related queries."


# math_agent: Agent = Agent(name="Babloo", 
#                         instructions= "",
#                         model=llm_model, 
#                         tools=[search])
# # [{"role": "system", "content": "..."}, {"role": "user", "content": "..."}, {"role": "assistant", "content": "..."}]

# async def call_agent():
#     # Call the agent with a specific input

#     user_context = UserContext(username="abdullah", email="zain@khan.com")
#     new_instructions = await special_prompt(RunContextWrapper(user_context), math_agent)
#     math_agent.instructions = new_instructions  # now it's a string

#     output = await Runner.run(
#         starting_agent=math_agent, 
#         input="search for the best math tutor in my area",
#         context=user_context
#         )
#     print(f"\n\nOutput: {output.final_output}\n\n")
    
# asyncio.run(call_agent())