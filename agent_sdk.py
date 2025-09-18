
# from agents import Agent, ModelSettings, Runner

# from dotenv import load_dotenv

# load_dotenv()



# # Low temperature (0.1) = Very focused, consistent answers
# agent_focused = Agent(
#     name="Math Tutor",
#     instructions="You are a precise math tutor.",
#     model_settings=ModelSettings(temperature=0.1)
# )

# agent_creative = Agent(
#     name="Story Writer",
#     instructions="You are a creative storyteller.",
#     model_settings=ModelSettings(temperature=0.1)
# )


# # Create a precise math tutor
# math_tutor = Agent(
#     name="Math Tutor",
#     instructions="You are a precise math tutor. Always show your work step by step.",
#     model_settings=ModelSettings(
#         temperature=0.1,  # Very focused
#         max_tokens=500    # Enough for detailed steps
#     )
# )

# result = Runner.run_sync(math_tutor, "Solve: 2x + 5 = 13")
# print(result.final_output)

# from agents import Agent, Runner
# from dotenv import load_dotenv

# load_dotenv()

# agent = Agent(name="Assistant", instructions="You are a helpful assistant")

# result = Runner.run_sync(agent, "Write a haiku about recursion in programming.")
# print(result.final_output)