import os
from config import FILE_LIMIT
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
name="get_file_content",
description="Gets file content at the specified path, constrained to the working directory.",
parameters=types.Schema(
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
            type=types.Type.STRING,
            description="The path where the file is, relative to the working directory. If not provided, will raise an error.",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    
    wd_abs = os.path.abspath(working_directory)
    target_abs = os.path.abspath(os.path.join(wd_abs, file_path))

    if os.path.commonpath([wd_abs, target_abs]) != wd_abs:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(target_abs):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        MAX_CHARS = FILE_LIMIT

        with open(target_abs, "r") as f:
            file_content_string = f.read(MAX_CHARS)
        return file_content_string
    except Exception as e:
        return f"Error: {e}"
    