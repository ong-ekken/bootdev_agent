import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
name="write_file",
description="Writes content to file at the specified path, constrained to the working directory.",
parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="The path where the file is, relative to the working directory. If not provided, create a new file.",
            ),
        "content": types.Schema(
            type=types.Type.STRING,
            description="The content to be written.",
            ),
        },
    ),
)


def write_file(working_directory, file_path, content):

    wd_abs = os.path.abspath(working_directory)
    target_abs = os.path.abspath(os.path.join(wd_abs, file_path))

    if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    try:
        with open(target_abs, "w") as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"    