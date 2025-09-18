from agents import RunContextWrapper, Agent

from agents import RunContextWrapper, Agent

# Step 1: Define the dynamic instructions
def basic_dynamic(context: RunContextWrapper, agent: Agent) -> str:
    return f"You are {agent.name}. Be helpful and friendly."

# Step 2: Create the agent
agent = Agent(
    name="Dynamic Agent",
    instructions=basic_dynamic
)

# Step 3: Example usage
if __name__ == "__main__":
    # Create context (without messages, just whatever default your class allows)
    context = RunContextWrapper(context={})

    # Run the agent with the context
    response = agent.instructions(context, agent)

    print(response)










# from dataclasses import dataclass
# from config import *


# @dataclass
# class UserInfo:
#     username:str
#     email:str


# def basic_dynamic(context: RunContextWrapper, agent: Agent) -> str:
#     return f"You are {agent.name}. Be helpful and friendly."

# agent = Agent(
#     name="Dynamic Agent",
#     instructions=basic_dynamic,
#     model=model
# )

# user_context= UserInfo(username="Zain Khan", email="zaindm@gmail.com")

# result= Runner.run_sync(agent, input="Display the string", context=user_context)

# print(result.final_output)