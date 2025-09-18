
import os
from dotenv import load_dotenv
from agents import Agent, Runner,ModelSettings, OpenAIChatCompletionsModel, AsyncOpenAI, set_tracing_disabled, RunContextWrapper

# 🌿 Load environment variables
load_dotenv()
set_tracing_disabled(disabled=True)

# 🔐 Setup Gemini client
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("Api key is not loaded.")
BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

external_client = AsyncOpenAI(api_key=GEMINI_API_KEY, base_url=BASE_URL)
model = OpenAIChatCompletionsModel(model="gemini-2.5-flash", openai_client=external_client)

# def main():
#     """Learn Dynamic Instructions with simple examples."""
#     print("🎭 Dynamic Instructions: Make Your Agent Adapt")
#     print("=" * 50)
    
#     # 🎯 Example 1: Basic Dynamic Instructions
#     print("\n🎭 Example 1: Basic Dynamic Instructions")
#     print("-" * 40)
    
#     def basic_dynamic(context: RunContextWrapper, agent: Agent) -> str:
#         """Basic dynamic instructions function."""
#         return f"You are {agent.name}. Be helpful and friendly."
    
#     agent_basic = Agent(
#         name="Dynamic Agent",
#         instructions=basic_dynamic,
#         model=model
#     )
    
#     result = Runner.run_sync(agent_basic, input="solve 2x +5 = 3")
#     print(result.final_output)

# if __name__ == "__main__":
#     main()


def main():

 # 🎯 Example 2: Context-Aware Instructions
    print("\n🎭 Example 2: Context-Aware Instructions")
    print("-" * 40)
    
    def context_aware(context: RunContextWrapper, agent: Agent) -> str:
        """Context-aware instructions based on message count."""
        message_count = len(getattr(context, 'messages', []))
        
        if message_count == 0:
            return "You are a welcoming assistant. Introduce yourself!"
        elif message_count < 3:
            return "You are a helpful assistant. Be encouraging and detailed."
        else:
            return "You are an experienced assistant. Be concise but thorough."
    
    agent_context = Agent(
        name="Context Aware Agent",
        instructions=context_aware,
        model=model,

    )
    
    # Test with multiple messages
    result1 = Runner.run_sync(agent_context, "Hello!")
    print("First message:")
    print(result1.final_output)
    
    result2 = Runner.run_sync(agent_context, "Tell me about Python")
    print("\nSecond message:")
    print(result2.final_output)

if __name__ == "__main__":
    main()