import os

def get_files_info(working_directory, directory="."):
    work_dir = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(work_dir, directory))
    
    # Will be True or False
    valid_target_dir = os.path.commonpath([work_dir, target_dir]) == work_dir

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    result = []
    for file in os.listdir(target_dir):
        try:
            checkpath = os.path.normpath(os.path.join(target_dir, file))
            if checkpath != target_dir:
                result.append(f'{file}: file_size={os.path.getsize(checkpath)} bytes, is_dir={os.path.isdir(checkpath)}')
        except:
            return "Error: Programm failed miserably"
    return result