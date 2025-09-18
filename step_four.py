from dataclasses import dataclass
from config import *



@dataclass
class UserInfo:
    name:str
    age:int
    uid:int

@function_tool
async def fetch_user_age(wrapper:RunContextWrapper[UserInfo])->str:
    "Fetch user data"
    return f"User {wrapper.context.name} and his{wrapper.context.age}, year old."

async def main():
    user_info = UserInfo(name="Zain Kh", age=34, uid=123)

    agent= Agent[UserInfo](
        name="Assistant",
        tools=[fetch_user_age],
        model_settings=ModelSettings(
            tool_choice="auto",
            temperature= 0.9,
            max_tokens = 250
        ),
        model=model,

    )

    result = await Runner.run(starting_agent=agent, input="what is the age of the user get smaller one", context=user_info)

    print(result.final_output)

if __name__=="__main__":
    asyncio.run(main())