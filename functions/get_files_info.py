
import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    try:
        working_directory = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_directory, directory))
        valid_target_dir = os.path.commonpath([working_directory, target_dir]) == working_directory
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir):
            return f'Error: "{directory}" is not a directory'

        contents = os.listdir(target_dir)
        lines = []
        for name in contents:
            file_size = os.path.getsize(os.path.join(target_dir, name))
            full_dir = os.path.isdir(os.path.join(target_dir, name))
            lines.append(f"- {name}: file_size={file_size} bytes, is_dir={full_dir}")
        return "\n".join(lines)
    except Exception as e:
        return f'Error: {e}'
    

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)