import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="List files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path to run python file, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(working_directory, file_path, args=None):
    absolute_path = os.path.abspath(working_directory)

    target_file = os.path.normpath(os.path.join(absolute_path, file_path))
    valid_target_file = (
        os.path.commonpath([absolute_path, target_file]) == absolute_path
    )
    if not valid_target_file:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if target_file.split(".")[-1] != "py":
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_file]

    if isinstance(args, list):
        command.extend(args)

    try:
        process_result: subprocess.CompletedProcess = subprocess.run(
            command,
            cwd=absolute_path,
            text=True,
            capture_output=True,
            timeout=30,
            # stdout=subprocess.STDOUT,
            # stderr=subprocess.STDOUT,
        )

        process_result.check_returncode()
        if not (process_result.stderr or process_result.stdout):
            return "No output produced"

        return f"STDOUT:{process_result.stdout} \nSTDERR: {process_result.stderr}"
    except subprocess.CalledProcessError as e:
        return f"Process exited with code {e}"
    except Exception as e:
        return f"Error: executing Python file: {e}"
