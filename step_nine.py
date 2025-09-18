from agents import RunContextWrapper, Agent

# Step 1: Define context-aware instructions
def context_aware(context: RunContextWrapper, agent: Agent) -> str:
    # Get messages safely from context (inside dict)
    messages = context.context.get("messages", [])
    message_count = len(messages)

    if message_count == 0:
        return "You are a welcoming assistant. Introduce yourself!"
    elif message_count < 3:
        return "You are a helpful assistant. Be encouraging and detailed."
    else:
        return "You are an experienced assistant. Be concise but thorough."


# Step 2: Create the agent
agent = Agent(
    name="Context Aware Agent",
    instructions=context_aware
)


# Step 3: Example usage
if __name__ == "__main__":
# Try different conversation lengths
    messages = []

    while True:
        user_input = input("You: ")
        if(user_input.lower() == "exit"):
            break
        messages.append(user_input)

        contexte = RunContextWrapper(context={"messages": messages})
        response = agent.instructions(contexte, agent)
        print(f"Agent: {response}")
