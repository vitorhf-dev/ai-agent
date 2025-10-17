import os

def write_file(working_directory, file_path, content):
    abs_workdir = os.path.abspath(working_directory)
    safe_path = os.path.abspath(os.path.join(abs_workdir, file_path))

    if not (safe_path == abs_workdir or safe_path.startswith(abs_workdir + os.sep)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    directory = os.path.dirname(safe_path)
    if directory and not os.path.exists(directory):
        try:
            os.makedirs(directory, exist_ok=True)
        except Exception as e:
            return f"Error: {str(e)}"
    
    try:
        with open(safe_path, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {str(e)}"