import os
from .config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    working_dir_abs = os.path.abspath(working_directory)
    file_path_abs = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_dir = os.path.commonpath([working_dir_abs, file_path_abs]) == working_dir_abs
    try:
        if not valid_target_dir:
            raise Exception(f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')
        if not os.path.isfile(file_path_abs):
            raise Exception(f'Error: File not found or is not a regular file: "{file_path}"')
        with open(file_path_abs) as f:  
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return(content)
    except Exception as intr:
        print(intr)
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a file, providing working directory and path to the file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to the file the contents are from, relative to the working directory (default is the working directory itself)",
            ),
        },
        required=["file_path"]
    ),
)