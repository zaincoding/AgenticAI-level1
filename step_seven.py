from dataclasses import dataclass

from config import*

  

@dataclass
class UserInfo:
    username:str
    student:str
    email:str

@function_tool
async def math_tool(ctx:RunContextWrapper[UserInfo], problem:str) ->str:
    print("""Solve math problems""")
    return f"Hi {ctx.context.username} here is your {problem} solution"

@function_tool
async def science_tool(ctx:RunContextWrapper[UserInfo], solution:str) ->str:
    print("""Solve Science problems""")
    return f"provide science related {solution}"

async def dynamic_instructions(ctx: RunContextWrapper[UserInfo], agent:Agent) ->str:
    return f"You are {agent.name}. The user is {ctx.context.username}"

expert_agent = Agent(
    name="Math Agent",
    instructions=dynamic_instructions,
    tools=[math_tool,science_tool],
    model = model
)

async def main():
    user_context = UserInfo(username="Zain Khan", student="Sciennce", email="Zain@gmail.com")
    query = input("Ask me: ")
    result = await Runner.run(expert_agent, input=query, context=user_context)

    print(result.final_output)
    

if __name__ == "__main__":
    asyncio.run(main())
