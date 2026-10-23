import os

def get_files_info(working_directory: str, directory: str = '.'):
    try:
        absolute_path = os.path.abspath(working_directory)
        construct_path = os.path.join(absolute_path, directory)
        target_dir = os.path.normpath(construct_path)
        path_list = [absolute_path, target_dir]
        valid_target_dir = os.path.commonpath(path_list) == absolute_path

        if valid_target_dir == False:
            return(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        if os.path.isdir(target_dir) == False:
            return(f'Error: "{directory}" is not a directory')

        file_info = []


        targ_listdir = os.listdir(target_dir)

        for item in targ_listdir:
            full_item_path = os.path.join(target_dir, item)
            file_size = os.path.getsize(full_item_path)
            file_name = item
            is_dir = os.path.isdir(full_item_path)
            file_info.append(f"- {file_name}: file_size={file_size}, is_dir={is_dir}")
        file_info = '\n'.join(file_info)
        return file_info




    except Exception as e:
        return f"Error: {e}"




schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
