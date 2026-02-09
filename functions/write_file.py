import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="List files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to write content in, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content that's needs to be written in the file",
            ),
        },
        required=["file_path", "content"],
    ),
)


def write_file(working_directory, file_path, content):
    absolute_path = os.path.abspath(working_directory)

    target_file = os.path.normpath(os.path.join(absolute_path, file_path))
    valid_target_file = (
        os.path.commonpath([absolute_path, target_file]) == absolute_path
    )
    if not valid_target_file:
        return f'Error: Cannot write "{file_path}" as it is outside the permitted working director'

    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    os.makedirs(os.path.dirname(target_file), exist_ok=True)

    try:
        with open(target_file, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        )
    except Exception as e:
        return f"Error: {e}"
