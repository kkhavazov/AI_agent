import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_dir = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs
    try:
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_path_abs):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'
    except Exception as intr:
        return intr
    command = ["python", file_path_abs]
    if args != None:
        command = command.extend(args)
    try:
        process = subprocess.run(command, text = True, timeout=30, capture_output=True)
        output = ""
        if process.returncode != 0:
            output = output + "Process exited with code X"
        elif process.stdout == None and process.stderr == 0:
            output = output + "No output produced"
        else:
            output += f"STDOUT: {process.stdout} STDERR: {process.stderr}"
        return output
    except Exception as intr:
        return intr
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run python file from the directory provided, with oprional args",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to file to where write contents relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to add"
                ),
                description="Optional to add to the process"
            )
        },
        required=["file_path"]
    ),
)