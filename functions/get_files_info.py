import os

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
    