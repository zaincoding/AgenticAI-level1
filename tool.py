from agents import Agent,Runner

from main import config

agent = Agent(
    name="General Agent",
)


result = Runner.run_sync(agent, "where is Russia?", run_config=config)


print(result.final_output)