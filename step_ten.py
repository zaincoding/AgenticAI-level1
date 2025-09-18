import asyncio
from config import *
import datetime

def time_based(context: RunContextWrapper, agent: Agent) -> str:
    current_hour = datetime.datetime.now().hour
    
    if 6 <= current_hour < 12:
        return f"You are {agent.name}. Good morning! Be energetic and positive."
    elif 12 <= current_hour < 17:
        return f"You are {agent.name}. Good afternoon! Be focused and productive."
    else:
        return f"You are {agent.name}. Good evening! Be calm and helpful."

agent = Agent(
    name="Time Aware Agent",
    instructions=time_based,
    model=model,
    model_settings= ModelSettings(
        temperature=0.1
    )
)





async def main():
    result = await Runner.run(
        agent,
        input="solve 2x + 5 = 4",
        context=RunContextWrapper(context={"messages": []})
    )
    print(result.final_output)

asyncio.run(main())
