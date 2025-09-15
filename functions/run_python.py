import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_working_dir = os.path.abspath(working_directory)
    abs_filepath = os.path.abspath(os.path.join(working_directory, file_path))

    if not abs_filepath.startswith(abs_working_dir):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(abs_filepath):
        return f'Error: File "{file_path}" not found.'
    
    if not abs_filepath.endswith('py'):
        return f'Error: "{file_path}" is not a Python file.'
    
    try:
        command = ['python', file_path]
        
        completed_process = subprocess.run(
            command,
            cwd = working_directory,
            timeout = 30,
            capture_output = True,

        )

        # Format the output
        output_parts = []
        
        # Add stdout if present
        if completed_process.stdout:
            output_parts.append(f"STDOUT: {completed_process.stdout.strip()}")
        
        # Add stderr if present
        if completed_process.stderr:
            output_parts.append(f"STDERR: {completed_process.stderr.strip()}")
        
        # Add exit code if non-zero
        if completed_process.returncode != 0:
            output_parts.append(f"Process exited with code {completed_process.returncode}")
        
        # Return formatted output or "No output produced."
        if output_parts:
            return "\n".join(output_parts)
        else:
            return "No output produced."
        
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python file in the specified working directory with optional arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read, relative to the working directory. If not provided, reads from the working directory itself.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Arguments to pass to the Python script."
                ),
                description="Optional arguments to pass to the Python script.",
            ),
        },
    ),
)