from config import *
import asyncio

@function_tool
def get_weather(city: str) -> str:
    """returns weather info for the specified city."""
    return f"The weather in {city} is sunny"

agent = Agent(
    name="Haiku agent",
    instructions="Always respond in haiku form",
    model=model,
    tools=[get_weather],
)

async def main():

    result =  await Runner.run(agent, "What the weather of karachi?.")
    print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())