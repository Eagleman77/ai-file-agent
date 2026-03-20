import os
from google.genai import types


def write_file(working_directory, file_path, content):
    
    try:
        ab_dir = os.path.abspath(working_directory)
        ab_path = os.path.normpath(os.path.join(ab_dir, file_path))

        if os.path.commonpath([ab_dir, ab_path]) != ab_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(ab_path):
            return f'Error: Cannot write to "{file_path} as it is a directory'

        os.makedirs(os.path.dirname(ab_path), exist_ok=True)

        with open(ab_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write content to a file at the given path.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write to.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
        },
        required=["file_path", "content"]
    ),
)