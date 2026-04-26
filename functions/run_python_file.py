import subprocess, os

def run_python_file(working_directory, file_path, args=None):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if abs_file_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", abs_file_path]
        if args:
            command.extend(args)
        process = subprocess.run(command, capture_output=True, text=True, timeout=30)
        output = ""
        stdout = None
        stderr = None
        if process.returncode != 0:
            output += f'\nProcess exited with code {process.returncode}'
        if process.stdout != "":
            stdout = f"\nSTDOUT: {process.stdout}"
            output += stdout
        if process.stderr != "":
            stderr = f"\nSTDERR: {process.stderr}"
            output += stderr
        if stdout is None and stderr is None:
            output += f"\nNo output produced"

        return output

    except Exception as e:
        return f"Error: executing Python file: {e}"