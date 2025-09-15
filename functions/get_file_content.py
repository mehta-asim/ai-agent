import os
from config import MAX_CHARS
from google.genai import types

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_filepath = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_filepath.startswith(abs_working_dir):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_filepath):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    try:
        with open(abs_filepath, "r") as f:
            file_content_string = f.read()

        if len(file_content_string) > MAX_CHARS:
            with open(abs_filepath, "r") as f:
                file_content_string = f.read(MAX_CHARS)
            
            file_content_string = file_content_string + f'[...File "{file_path}" truncated at 10000 characters]'
        
        return file_content_string

    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets the content of a specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory. If not provided, reads from the working directory itself.",
            ),
        },
    ),
)