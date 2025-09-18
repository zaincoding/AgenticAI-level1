import asyncio
import random
from agents import ItemHelpers
from config import *

# Define a tool
@function_tool
async def how_many_jokes() -> int:
    """Decide how many jokes to tell."""
    return random.randint(1, 4)

@function_tool
async def tell_joke() -> str:
    """Return a single random joke."""
    jokes = [
        "Why don't skeletons fight each other? They don't have the guts!",
        "What do you call fake spaghetti? An impasta!",
        "Why did the scarecrow win an award? Because he was outstanding in his field!",
        "Why can't you give Elsa a balloon? Because she will let it go!",
        "What do you call cheese that isn't yours? Nacho cheese!",
    ]
    return random.choice(jokes)

async def main():
    agent = Agent(
        name="jookes",
        instructions=("You are a helpful assistant. First, determine how many jokes to tell." 
        "then using the 'how_many_jokes' tool, and then call 'tell_joke' tool " 
        "That many times and present the joke in a nice list"),
        # instructions="You are a joker assistant, tell as many joks as required, but it should be nice one",
        tools=[how_many_jokes, tell_joke],
        model=model
    )

    # ✅ Await the streamed run
    result = Runner.run_streamed(agent, input="tell me five jokes about a king.")

    # async for event in result.stream_events():
        
    #   if hasattr(event, "item"):  # ✅ Only access .item if present

    #     if event.item.type == "message_output_item":
    #         print(ItemHelpers.text_message_output(event.item))



            
    async for event in result.stream_events():
        if hasattr(event, "item"):

            if event.item.type == "tool_call_output_item":
                print(f"Tool Output: {event.item.output} ")

            elif event.item.type == "message_output_item":
                print(ItemHelpers.text_message_output(event.item))

            

if __name__ == "__main__":
     asyncio.run(main())
