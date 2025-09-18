from agents import Agent, Runner, AsyncOpenAI, set_default_openai_client, set_tracing_disabled, set_default_openai_api

gemini_api_key =""
set_tracing_disabled(True)
set_default_openai_api("chat_completions")

external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)
set_default_openai_client(external_client)

agent: Agent = Agent(name="Assistant", instructions="You are a helpful assistant", model="gemini-2.0-flash")

result = Runner.run_sync(agent, "Hello")

print(result.final_output)




# import asyncio
# from agents import Agent, Runner, RunConfig,OpenAIChatCompletionsModel,AsyncOpenAI, set_tracing_disabled
# from dotenv import load_dotenv
# import os


# load_dotenv()

# open_api_key= os.getenv("GEMINI_API_KEY")

# external_client=AsyncOpenAI(
#       api_key= open_api_key,
#      base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
# )

# set_tracing_disabled(disabled=True)


# async def main():

#     agent = Agent(

#         name="Assistant",
#         instructions="Translate english into urdu with urdu alpabits.",

#         model=OpenAIChatCompletionsModel(

#             model="gemini-2.0-flash",
#             openai_client=external_client
#         )

#     )
#     user_input = input("Enter your input: ")
#     result = await Runner.run(agent, input=user_input)


#     print(result.final_output)


# if __name__ == "__main__":
#     asyncio.run(main())
    