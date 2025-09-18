from agents import Agent, Runner, function_tool
import asyncio
from dotenv import load_dotenv


load_dotenv()

# A focused sub-agent
proofreader = Agent(
    name="Proofreader",
    instructions="Fix grammar and punctuation. Keep meaning. Reply only with the corrected text."
)

@function_tool
async def proofread_text(text: str) -> str:
    """Fix grammar and punctuation; return only corrected text."""
    result = await Runner.run(proofreader, text, max_turns=3)
    return str(result.final_output)

# Main agent that uses the proofreader as just another tool
teacher_agent = Agent(
    name="Teacher",
    instructions="Help students write clearly. Use tools when asked to fix text.",
    tools=[proofread_text],
)

async def main():
    result = await Runner.run(teacher_agent, "today weather nice but i dont think it will rain maybe go park later.")
    print(result.final_output)


if __name__ == "__main__":
   asyncio.run(main())