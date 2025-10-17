import sys
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import *

load_dotenv()
if len(sys.argv) ==  1:
    print("Error, no prompt provided")
    sys.exit(1)

system_prompt =  """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

user_prompt = " ".join(sys.argv[1:])
messages = [
    types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    print("Error, GEMINI_API_KEY not set")
    sys.exit(1)

client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model="gemini-2.0-flash-001",
    contents=messages,
    config=types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt,
        )  
)

if "--verbose" in user_prompt:
    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
if response.function_calls:
    for call in response.function_calls:
        print(f"Calling function: {call.name}({call.args})")
else:
    print(response.text)
