from agents import Agent, AgentHooks, Runner,ModelSettings
import asyncio
from config import *
# from dotenv import load_dotenv

# load_dotenv()

# Create a custom hook class for our agent
class MyAgentHooks(AgentHooks):
    async def on_start(self, context, agent):
        print(f"🕘 {agent.name} is starting up!")
    
    async def on_llm_start(self, _, agent, __, ___):
        print(f"📞 {agent.name} is asking AI for help")
    
    async def on_llm_end(self, context, agent,response):
        print(f"🧠✨ {agent.name} got AI response ")
    
    async def on_tool_start(self, context, agent, tool):
        print(f"🔨 {agent.name} is using {tool.name}")
    
    async def on_tool_end(self, context, agent, tool, result):
        print(f"✅ {agent.name} finished using {tool.name}")
    
    async def on_end(self, context, agent, output):
        print(f"🎉 {agent.name} completed the task!")

# Create an agent
my_agent = Agent(
    name="Helper Bot",
    instructions="You are a friendly assistant that helps with simple tasks.",
    model_settings=ModelSettings(
        max_tokesn=150
    ),
    model=model
)

# Attach hooks
my_agent.hooks = MyAgentHooks()

# Run the agent with some input
async def main():
    result = await Runner.run(my_agent, "Tell me a fun fact about space.")
    print("\n--- Final Output ---")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
