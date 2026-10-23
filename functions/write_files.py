import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        construct_path = os.path.join(working_directory, file_path)
        target_dir = os.path.normpath(construct_path)
        abs_target_dir = os.path.abspath(target_dir)
        path_list = [absolute_path, abs_target_dir]
        valid_target_file = os.path.commonpath(path_list) == absolute_path

        if valid_target_file == False:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(abs_target_dir) == True:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        parent_dir = os.path.dirname(abs_target_dir)
        os.makedirs(parent_dir, exist_ok=True)


        with open(abs_target_dir, "w") as f:
             f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f"Error: {e}"

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes to files in specified directory",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                },
                "content": {
                    "type": "string",
                },
            },
            "required": [
                "file_path",
                "content"
            ],
        },
    },
}
