# from agents import GuardrailFunctionOutput,ModelSettings,InputGuardrailTripwireTriggered,TResponseInputItem,input_guardrail,Agent,RunContextWrapper, Runner
# from pydantic import BaseModel
import asyncio
from config import *

# # from config import*

# class Mathwork(BaseModel):
#     is_math_work:bool
#     reasoning:str

# math_agent = Agent(
#     name="Homework Police",
#     instructions="Check if the user query is related to home work",
#     output_type=Mathwork,
#     model_settings=ModelSettings(
#         max_tokens=100
#     )
# )

# @input_guardrail
# async def math_work(ctx:RunContextWrapper[None], 
# agent:Agent,
#  input:str | list[TResponseInputItem])->GuardrailFunctionOutput:
#     result=await Runner.run(math_agent, input, context=ctx.context)

#     return GuardrailFunctionOutput(
#         output_info = result.final_output,
#         tripwire_triggered = result.final_output.is_math_work
#     )

# customer_agent=Agent(
#     name="Customer Support",
#     instructions="Solve customer related queries",
#     input_guardrails=[math_work],
#     model_settings=ModelSettings(
#         max_tokesn=100
#     )
# )

# async def customer_support():
    
#     try:
#         await Runner.run(customer_agent, "how to solve matrix question?")
#         print("Guardrail failed home workd realted request passed through.")

#     except InputGuardrailTripwireTriggered:
#         print("Success! home work related request blocked") 

# if __name__ == "__main__":
#      asyncio.run(customer_support())











# Practical Example 2: Sensitive Information Detection (Output Guardrail)

from pydantic import BaseModel
from agents import (
    Agent,
    GuardrailFunctionOutput,
    OutputGuardrailTripwireTriggered,
    RunContextWrapper,
    Runner,
    output_guardrail,
)

class MessageOutput(BaseModel): 
    response: str

class SensitivityCheck(BaseModel): 
    contains_sensitive_info: bool
    reasoning: str
    confidence_level: int  # 1-10 scale

# Fast guardrail agent for checking outputs
sensitivity_guardrail_agent = Agent(
    name="Privacy Guardian",
    instructions="""
    Check if the response contains:
    - Personal information (SSN, addresses, phone numbers)
    - Internal company information
    - Confidential data
    - Inappropriate personal details
    
    Be thorough but not overly sensitive to normal business information.
    """,
    output_type=SensitivityCheck,
    model=model
)

@output_guardrail
async def privacy_guardrail(  
    ctx: RunContextWrapper, 
    agent: Agent, 
    output: MessageOutput
) -> GuardrailFunctionOutput:
    # Check the agent's response for sensitive content
    result = await Runner.run(
        sensitivity_guardrail_agent, 
        f"Please analyze this customer service response: {output.response}", 
        context=ctx.context
    )
    
    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered=result.final_output.contains_sensitive_info,
    )

# Main customer support agent with output guardrail
support_agent = Agent( 
    name="Customer Support Agent",
    instructions="Help customers with their questions. Be friendly and informative.",
    output_guardrails=[privacy_guardrail],  # Add our privacy check
    output_type=MessageOutput,
    model=model
)

async def test_privacy_protection():
    try:
        # This might generate a response with sensitive info
        result = await Runner.run(
            support_agent, 
            "What's my account status for john.doe@email.com?"
        )
        print(f"✅ Response approved: {result.final_output.response}")
    
    except OutputGuardrailTripwireTriggered as e:
        print("🛑 Response blocked - contained sensitive information!")
        # Send a generic response instead
        fallback_message = "I apologize, but I need to verify your identity before sharing account details."
    

if __name__ == "__main__":
     asyncio.run(test_privacy_protection())