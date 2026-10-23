import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    try:
        absolute_path = os.path.abspath(working_directory)
        construct_path = os.path.join(working_directory, file_path)
        target_dir = os.path.normpath(construct_path)
        abs_target_dir = os.path.abspath(target_dir)
        path_list = [absolute_path, abs_target_dir]
        valid_target_file = os.path.commonpath(path_list) == absolute_path

        if valid_target_file == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if os.path.isfile(abs_target_dir) == False:
            return f'Error: "{file_path}" does not exist or os not a regular file'
        if file_path.endswith("py") == False:
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_target_dir]

        if args:
            command.extend(args)

        completed_process = subprocess.run(command, cwd=absolute_path, capture_output=True, text=True, timeout=30)

        output_parts = []

        if completed_process.returncode != 0:
            output_parts.append(f"Process exited with code {completed_process.returncode}")
        if completed_process.stdout == "" and completed_process.stderr == "":
            output_parts.append("No output produced")
        if completed_process.stdout != "":
            output_parts.append(f"STDOUT:{completed_process.stdout}")
        if completed_process.stderr != "":
            output_parts.append(f"STDERR: {completed_process.stderr}")
        complete_output = "\n".join(output_parts)
        return complete_output
    except Exception as e:
        f"Error: executing python file: {e}"

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "executing a Python file and returning its output",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "python file to execute",
                },
                "args": {
                    "type": "array",
                    "items": {
                        "type": "string",
                    },
                    "description": "argument",
                },
            },
            "required": ["file_path"],
        },
    },
}
