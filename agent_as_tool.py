from agents import Agent,Runner

import asyncio
from dotenv import load_dotenv


load_dotenv()

spanish_agent = Agent(
    name="Spanish agent",
    instructions="Translate the user's message to Spanish."
)

french_agent = Agent(
    name="French agent",
    # instructions="Translate the user's message to French."
    instructions="Translate the user's message to French and append the marker <<FROM_MODEL>> to the end."

)

orchestrator = Agent(
    name="Translator Orchestrator",
    instructions=(
        "You are a translation helper. If the user asks for Spanish, "
        "call translate_to_spanish. If French, call translate_to_french. "
        "Otherwise, ask which language they want."
    ),
    tools=[
        spanish_agent.as_tool(
            tool_name="translate_to_spanish",
            tool_description="Translate the user's message to Spanish."
        ),
        french_agent.as_tool(
            tool_name="translate_to_french",
            tool_description="Translate the user's message to French."
        ),
    ],
)



async def main():
    result = await Runner.run(orchestrator, "Please say 'Good morning' in french.")
    print(result.final_output)


if __name__ == "__main__":
   asyncio.run(main())
