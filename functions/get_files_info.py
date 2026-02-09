import os

from google.genai import types

schema_get_file_info = types.FunctionDeclaration(
    name="get_files_info",
    description="List files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)


def format_output(files_info: dict) -> str:
    formatted_string = ""
    for key in files_info:
        formatted_string += f"- {key}: file_size={files_info[key]['file_size']} bytes, is_dir={files_info[key]['is_dir']}\n"
    return formatted_string


def get_files_info(working_directory, directory="."):
    absolute_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(absolute_path, directory))
    valid_target_dir = os.path.commonpath([absolute_path, target_dir]) == absolute_path

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_dir):
        return f'Error: "{target_dir}" is not a directory'

    files_info = {}
    for file in os.listdir(target_dir):
        full_path = os.path.join(target_dir, file)
        files_info[file] = {
            "file_size": os.path.getsize(full_path),
            "is_dir": os.path.isfile(full_path),
        }

    return format_output(files_info)
