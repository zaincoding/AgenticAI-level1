import os
import asyncio
from dotenv import load_dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel, AsyncOpenAI, set_tracing_disabled,handoff

# 🌿 Load environment variables
load_dotenv()
set_tracing_disabled(disabled=True)

# os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY", "")

# 🔐 Setup Gemini client
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

external_client = AsyncOpenAI(api_key=GEMINI_API_KEY, base_url=BASE_URL)
model = OpenAIChatCompletionsModel(model="gemini-2.5-flash", openai_client=external_client)



billing_agent = Agent(name="Billing agent", instructions="Handle billing questions.", model=model)
refund_agent  = Agent(name="Refund agent",  instructions="Handle refunds.", model=model)

triage_agent = Agent(
    name="Triage agent",
    instructions=(
        "Help the user with their questions. "
        "If they ask about billing, handoff to the Billing agent. "
        "If they ask about refunds, handoff to the Refund agent."
    ),
    handoffs=[billing_agent, refund_agent],  # either direct agent or `handoff(...)`
    model=model
)

async def main():
    result = await Runner.run(triage_agent, "I need to check my billing status.")
    print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())
