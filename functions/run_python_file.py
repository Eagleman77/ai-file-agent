import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):

    try:
        
        ab_dir = os.path.abspath(working_directory)
        ab_path = os.path.normpath(os.path.join(ab_dir, file_path))

        if os.path.commonpath([ab_dir, ab_path]) != ab_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(ab_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not ab_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", ab_path]

        if args:
            command.extend(args)

        result = subprocess.run(command, cwd=ab_dir, capture_output=True, text=True, timeout=30)

        sub_results = []

        if result.returncode != 0:
            sub_results.append(f"Process exited with code {result.returncode}")

        if not result.stdout and  not result.stderr:
            sub_results.append("No output produced")

        else:
            if result.stdout:
                sub_results.append(f"STDOUT: \n{result.stdout}")
            if result.stderr:
                sub_results.append(f"STDERR: \n{result.stderr}")

        return "\n".join(sub_results)

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a given python file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to run.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="A list of optional command line arguments to pass to the Python script.",
            )
        },
        required=["file_path"]
    ),
)