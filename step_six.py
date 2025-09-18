from dataclasses import dataclass

from config import*


@dataclass 
class UserContext:
    name:str
    email: str | None = None

@function_tool
async def search(local_context: UserContext, query:str):
    import time
    time.sleep(30)
    return "No data found."

math_agent=Agent(
    name="Math Expert",
    instructions="You are expert in mathmatics",
    tools=[search],
    model_settings=ModelSettings(
        temperature=0.1
    ),
    model=model
)

science_agent= Agent(
    name="Science Tutor",
    instructions="You are a helpfull Science assistance.",
    tools=[search],
    model=model
)

async def route_query(query:str, context:UserContext):

    query_lower = query.lower()

    if "math"in query_lower or "equation" in query_lower:
        return await Runner.run(math_agent, input=query, context=context)
    
    elif "science" in query_lower or "physics" in query_lower:
        return await Runner.run(science_agent, input=query, context=context)
    else:
         return "Sorry, i don't know which expert to use."
    




if __name__ == "__main__":
    while True:
        select = input("Please select a topic(science,math) or press q to quite ")
        if select.lower() == "q":
          break
        ask = input("Your question? ")
        query = f"{select}, {ask}"
        user_context = UserContext(name="Zain Khan") 
        result = asyncio.run(route_query(query, user_context))
        print(result)
