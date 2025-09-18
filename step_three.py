from dataclasses import dataclass
from config import *


@dataclass
class UserInfo:
    name:str
    age:int
    city:str
    developer:str
    profession:str
    whois:str = ""



@function_tool
async def fetch_user_name(wrapper: RunContextWrapper[UserInfo]) -> str:
    """Fetch only the user's name."""
    return f"User's name is {wrapper.context.name}"

@function_tool
async def fetch_user_age(wrapper: RunContextWrapper[UserInfo]) -> str:
    """Fetch only the user's age."""
    return f"User's age is {wrapper.context.age}"

@function_tool
async def fetch_user_profession(wrapper: RunContextWrapper[UserInfo]) -> str:
    """Fetch only the user's profession."""
    return f"User's profession is {wrapper.context.profession}"

@function_tool
async def fetch_user_location(wrapper: RunContextWrapper[UserInfo]) -> str:
    """Fetch only the user's location."""
    return f"User lives in {wrapper.context.city}"

@function_tool
async def fetch_developer(wrapper: RunContextWrapper[UserInfo]) -> str:
    """Fetch the developer of this chatbot."""
    return f"The developer of this chatbot is {wrapper.context.developer}"

@function_tool
async def fetch_zain(wrapper: RunContextWrapper[UserInfo])->str:
    """Fetch the name and and his profession"""
    return f"{wrapper.context.name} is a {wrapper.context.profession}"


# @function_tool
# async def fetch_user_info(wrapper: RunContextWrapper[UserInfo])->str:
#     """Fetch the name of the developer of this chatbot.\n his is
#      profession he\
#         lives in"""

#     return f"""User {wrapper.context.name}, and his age {wrapper.context.age} his city {wrapper.context.city}
#     the developer {wrapper.context.developer} he is a {wrapper.context.profession}"""

async def main():
    
    user_info = UserInfo(name="Zain Khan", city="Karachi", age=33, developer="Zain Khan", profession="Software Engineer"
                         ,whois="")

    agent=Agent[UserInfo](
        name="Assistant",
        tools=[fetch_user_name, fetch_user_age, fetch_developer,fetch_user_location, fetch_user_profession, fetch_zain],
        model=model
    )
    user_input = input("Ask me: ")
    result = await Runner.run(
       starting_agent=agent,
       input=user_input,
       context=user_info
   )

    print(result.final_output)


if __name__=="__main__":
   asyncio.run(main())




























# from dataclasses import dataclass
# from config import *

# @dataclass
# class UserInfo:
#     age:int
#     name:str
#     city:str


# @function_tool
# async def fetch_user_age(wrapper:RunContextWrapper[UserInfo])->str:
#     return f"User {wrapper.context.age} year old & it's name is{wrapper.context.name} live in {wrapper.context.city}."

# async def main():

#     user_info = UserInfo(name="Zain Khan", age=25, city="karachi")

#     agent= Agent[UserInfo](
#         name="Assistant",
#         tools=[fetch_user_age],
#         model=model
#     )

#     result = await Runner.run(
#         starting_agent=agent,
#         input="Waht is the age of the user and where he live",
#         context=user_info,

#     )

#     print(result.final_output)


# if __name__ == "__main__":
#     asyncio.run(main())
