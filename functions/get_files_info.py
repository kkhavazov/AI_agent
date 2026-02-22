import os
from google.genai import types
def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    try:
        if not valid_target_dir:
            raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        if not os.path.isdir(working_dir_abs + "/" + directory):
            raise Exception(f'Error: "{directory}" is not a directory')
        print(f"Result for '{directory}' directory:")
        for item in os.listdir(target_dir):
            print(f"    - {item}: file_size={os.path.getsize(target_dir+"/"+item)}, is_dir={os.path.isdir(target_dir+"/"+item)}")
    except Exception as inst:
        print(inst)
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