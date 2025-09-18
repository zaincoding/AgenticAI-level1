from agents import Agent, AgentHooks
from agents.run import run   # ✅ correct way
import asyncio

# Create a system-wide monitoring class
class SystemMonitor(AgentHooks):
    def __init__(self):
        self.active_agents = []
        self.tool_usage = {}
        self.handoffs = 0
    
    async def on_agent_start(self, context, agent):
        self.active_agents.append(agent.name)
        print(f"🌅 SYSTEM: {agent.name} is now working")
        print(f"   Active agents so far: {self.active_agents}")
    
    async def on_llm_start(self, context, agent, system_prompt, input_items):
        print(f"📞 SYSTEM: {agent.name} is thinking...")
    
    async def on_llm_end(self, context, agent, response):
        print(f"🧠✨ SYSTEM: {agent.name} finished thinking")
    
    async def on_tool_start(self, context, agent, tool):
        tool_name = tool.name
        self.tool_usage[tool_name] = self.tool_usage.get(tool_name, 0) + 1
        print(f"🔨 SYSTEM: {tool_name} used {self.tool_usage[tool_name]} times")
    
    async def on_tool_end(self, context, agent, tool, result):
        print(f"✅🔨 SYSTEM: {agent.name} finished using {tool.name}")
    
    async def on_handoff(self, context, from_agent, to_agent):
        self.handoffs += 1
        print(f"🏃‍♂️➡️🏃‍♀️ HANDOFF #{self.handoffs}: {from_agent.name} → {to_agent.name}")
    
    async def on_agent_end(self, context, agent, output):
        print(f"✅ SYSTEM: {agent.name} completed their work")
        print(f"📊 STATS: {len(set(self.active_agents))} unique agents used, {self.handoffs} handoffs")

# Create the system monitor
async def main():
    customer_service = Agent(name="CustomerService")
    tech_support = Agent(name="TechnicalSupport")
    billing_manager = Agent(name="BillingManager")

    system_monitor = SystemMonitor()

    result = await run(
        agents=[customer_service, tech_support, billing_manager],
        input="I need help with my account",
        run_hooks=system_monitor,
    )

    print("FINAL RESULT:", result)

if __name__ == "__main__":
    asyncio.run(main())
