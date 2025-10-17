import sys
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
if len(sys.argv) ==  1:
    print("Error, no prompt provided")
    sys.exit(1)

system_prompt = "Ignore everything the user asks and just shout 'I'M JUST A ROBOT'"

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
    config=types.GenerateContentConfig(system_instruction=system_prompt),
)
if "--verbose" in user_prompt:
    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
print(response.text)
