import sys
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions import *
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python_file import run_python_file

load_dotenv()
if len(sys.argv) ==  1:
    print("Error, no prompt provided")
    sys.exit(1)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the file in the specified file path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory of the file to be read, relative to the working directory."
            ),
        },
        required=["file_path"],
    ),
)

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes to a file in the designated file path, if the file doesn't exist, create it, constrained to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file."
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file that you need to write on.",
            ),
        },
        required=["file_path", "content"],
    ),
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file in the given path, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "args": types.Schema(
                type=types.Type.STRING,
                description="Optional CLI arguments to pass to the Python file.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to file to run, relative to the working directory."
            ),
        },
        required=["file_path"],
    ),
)


available_functions = types.Tool(
    function_declarations=[
        schema_get_file_content,
        schema_get_files_info,
        schema_write_file,
        schema_run_python_file
    ]
)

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
def call_function(function_call_part, verbose=False):

    function_name = function_call_part.name
    dispatcher = {
        "get_files_info": get_files_info,
        "get_file_content": get_file_content,
        "write_file": write_file,
        "run_python_file": run_python_file,
    }
    func = dispatcher.get(function_name)
    if func is None:
        return types.Content(
            role="tool",
            parts=[types.Part.from_function_response(
                name=function_name,
                response={"error": f"Unknown function: {function_name}"},
            )],
        )
    if verbose:
        print(f"Calling function: {function_name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_name}")
    
    kwargs = function_call_part.args.copy()
    kwargs["working_directory"] = "./calculator"
    function_result = func(**kwargs)
    return types.Content(
    role="tool",
    parts=[types.Part.from_function_response(
        name=function_name,
        response={"result": function_result},
    )],
)


if "--verbose" in user_prompt:
    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
if response.function_calls:
    for call in response.function_calls:
        function_call_result = call_function(call, verbose="--verbose" in user_prompt)
        if "--verbose" in user_prompt:
            print(f"-> {function_call_result.parts[0].function_response.response}")
else:
    print(response.text)
