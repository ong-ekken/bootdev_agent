import os
from google.genai import types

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

available_functions = types.Tool(
function_declarations=[
    schema_get_files_info,
    ]
)

def get_files_info(working_directory, directory="."):

    wd_abs = os.path.abspath(working_directory)
    target_abs = os.path.abspath(os.path.join(wd_abs, directory))

    if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    elif not os.path.isdir(target_abs):
        return f'Error: "{directory}" is not a directory'

    try:
        s = []
        for file in os.listdir(target_abs):
            file_abs = os.path.abspath(os.path.join(target_abs, file))
            s.append(f"- {file}: file_size={os.path.getsize(file_abs)} bytes, is_dir={os.path.isdir(file_abs)}")
        return s
    except Exception as e:
        return f"Error: {e}"
    