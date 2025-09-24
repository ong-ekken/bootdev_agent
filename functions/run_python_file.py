import os
import sys
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
name="run_python_file",
description="Runs a pyhon file at the specified path, constrained to the working directory.",
parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="The path where the python file is, may be absolute or relative to the working directory. If not provided, will raise an error.",
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=[]):

    wd_abs = os.path.abspath(working_directory)
    target_abs = os.path.abspath(os.path.join(wd_abs, file_path))

    if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(target_abs):
        return f'Error: File "{file_path}" not found.'
    elif not file_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        completed_process = subprocess.run([sys.executable, target_abs] + list(args), capture_output=True, timeout=30, cwd=wd_abs, text=True)
        if completed_process.stdout == "" and completed_process.stderr == "":
            return "No output produced."
        else:
            return_str = ""
            return_str += f"STDOUT: {completed_process.stdout}\n"
            return_str += f"STDERR: {completed_process.stderr}\n"
        if completed_process.returncode != 0:
            return_str += f"Process exited with code {completed_process.returncode}\n"
        return return_str
    except Exception as e:
        return f"Error: executing Python file: {e}"