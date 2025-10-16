import os
import subprocess

def run_python_file(working_directory, file_path, args=[]):
    abs_workdir = os.path.abspath(working_directory)
    safe_path = os.path.abspath(os.path.join(abs_workdir, file_path))

    if not (safe_path == abs_workdir or safe_path.startswith(abs_workdir + os.sep)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(safe_path):
        return f'Error: File "{file_path}" not found.'
    if not safe_path.endswith(".py"):
       return f'Error: "{file_path}" is not a Python file.'

    cmd_list = ["python", safe_path, *args]
    try:
        process = subprocess.run(cmd_list, cwd=abs_workdir, capture_output=True, text=True, timeout=30)
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
    stdout, stderr = process.stdout or "", process.stderr or ""
    if not stdout and not stderr:
        return "No output produced."
    
    parts = [f"STDOUT: {stdout}", f"STDERR: {stderr}"]
    if process.returncode != 0:
        parts.append(f"Process exited with code {process.returncode}")
    return "\n".join(parts)

        
