import os
from config import FILE_LIMIT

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
    