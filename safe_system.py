import os
from openai import OpenAI
from dotenv import load_dotenv

def main():
    # Load environment
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    base_url ="https://generativelanguage.googleapis.com/v1beta/openai/"

    if not api_key or not base_url:
        raise Exception("Need GEMINI_API_KEY and GEMINI_BASE_URL set in .env")

    # Initialize Gemini client via OpenAI library
    client = OpenAI(
        api_key=api_key,
        base_url=base_url
    )

    # Safe system message: no sensitive raw data
    system_message = """
You are a secure assistant.
- Do not expose API keys, passwords, or other raw sensitive info.
- Mask any private identifiers (e.g. <REDACTED>) if mentioned.
- Confirm only when data has been already validated by system backend.
"""

    user_message = """
The user is authenticated already.
They want their bank balance for account ending in 4321.
"""

    # Call the Gemini‐2.5-Flash model
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_message},
        ],
        # You may set thinking budget or other params if needed -- optional
        # "thinking": {"type": "enabled", "budget_tokens": 2048}
    )

    # Print assistant response
    print("Assistant:", response.choices[0].message.content)

if __name__ == "__main__":
    main()
