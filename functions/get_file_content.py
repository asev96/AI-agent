import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        construct_path = os.path.join(working_directory, file_path)
        target_dir = os.path.normpath(construct_path)
        abs_target_dir = os.path.abspath(target_dir)
        path_list = [absolute_path, abs_target_dir]
        valid_target_file = os.path.commonpath(path_list) == absolute_path

        if valid_target_file == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(abs_target_dir) == False:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        if valid_target_file == True:
            with open(abs_target_dir) as f:
                read_data = f.read(MAX_CHARS)
                if f.read(1):
                    read_data += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                return read_data
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = {
    "type": "function",
    "function" : {
        "name": "get_file_content",
        "description": "Reads file content from a specific working directory and returns it to the terminal",
        "parameters": {
            "type": "object",
            "properties": {
            "file_path": {
                "type": "string",
                "description": "File path, relative to the working directory (default is the working directory itself)",
                },
            },
            "required": ["file_path"]
        },
    },
}
