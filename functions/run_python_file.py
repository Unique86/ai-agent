import os
import subprocess
from google.genai import types
def run_python_file(working_directory, file_path, args=None):
    try:
        full_path = os.path.join(working_directory, file_path)
        absolute_file_path = os.path.abspath(full_path)
        is_regular_file = os.path.isfile(absolute_file_path)
        absolute_working_directory = os.path.abspath(working_directory)
        common = os.path.commonpath([absolute_working_directory, absolute_file_path])

        if common != absolute_working_directory:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        

        if not is_regular_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", absolute_file_path]
        if args is not None:
            command.extend(args)
        
        result = subprocess.run(command,
                                cwd=absolute_working_directory,
                                capture_output=True,
                                text=True,
                                timeout=30
                                )
        output = []
        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")
        
        if result.stdout:
            output.append(f'STDOUT: {result.stdout.strip()}')
        if result.stderr:
            output.append(f"STDERR: {result.stderr.strip()}")
        if not result.stdout and not result.stderr:
            output.append("No output produced")
        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file relative to the working directory with optional arguments, capturing and returning the output or any errors produced during execution",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of string arguments to pass to the Python file during execution",
            ),
        },
    ),
)