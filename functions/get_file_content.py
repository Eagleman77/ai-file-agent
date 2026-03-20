import os
from config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):

    try:
        # Get absolute paths for inputs
        ab_dir = os.path.abspath(working_directory)
        ab_path = os.path.normpath(os.path.join(ab_dir, file_path))

        # Validate file path is inside of working directory
        if os.path.commonpath([ab_dir, ab_path]) != ab_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Validate if file path is a file
        if not os.path.isfile(ab_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Open and read the file & return it
        with open(ab_path, "r") as f:
            content = f.read(MAX_CHARS)
            leftover = f.read(1)

            # After reading the first MAX_CHARS see if more exists
            if leftover:
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content
    except Exception as e:
        return f"Error: {e}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read and return the contents of a file as a string, up to a given character limit.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to read.",
            ),
            "char_limit": types.Schema(
                type=types.Type.INTEGER,
                description="The max characters to return.",
            )
        },
        required=["file_path"]
    ),
)