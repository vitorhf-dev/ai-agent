import os
from google import genai
from google.genai import types



def get_files_info(working_directory, directory="."):
    absolute_workdir = os.path.abspath(working_directory)
    absolute_targetdir = os.path.abspath(os.path.join(working_directory, directory))
    inside = absolute_targetdir == absolute_workdir or absolute_targetdir.startswith(absolute_workdir + os.sep)
    if not inside:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(absolute_targetdir):
        return f'Error: "{directory}" is not a directory'
    
    try:
        lines= []
        for name in os.listdir(absolute_targetdir):
            p = os.path.join(absolute_targetdir, name)
            size = os.path.getsize(p)
            is_dir = os.path.isdir(p)
            lines.append(f'- {name}: file_size={size} bytes, is_dir={is_dir}')
        return "\n".join(lines)
    except Exception as e:
        return f'Error: {e}'
    
