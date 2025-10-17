import os
from config import MAX_CHARS
from google.genai import types
from functions import *


def get_file_content(working_directory, file_path):
    abs_workdir = os.path.abspath(working_directory)
    safe_path = os.path.abspath(os.path.join(abs_workdir, file_path))
    if not safe_path.startswith(abs_workdir + os.sep):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if os.path.isfile(safe_path) == False:
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        with open(safe_path, "r") as f:
            content = f.read(MAX_CHARS + 1)
        if len(content) > MAX_CHARS:
            content = content[:MAX_CHARS] + f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return content
    except Exception as e:
        return f"Error: {e}"