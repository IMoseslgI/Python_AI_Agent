import os
from google.genai import types

def get_files_info(working_directory, directory="."):
   abs_working_dir = os.path.abspath(working_directory)
   target = os.path.abspath(os.path.join(working_directory, directory))
   if not target.startswith(abs_working_dir):
      return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
   if os.path.isdir(target) == False:
      return f'Error: "{directory}" is not a directory'
   try:
      files_info = []
      for filename in os.listdir(target):
         path = os.path.join(target, filename)
         file_size = 0
         is_dir = os.path.isdir(path)
         file_size = os.path.getsize(path)
         files_info.append(f"- {filename}: file_size={file_size} bytes, is_dir={is_dir}")
      return "\n".join(files_info)
   except Exception as e:
      return f"Error: {e}"
schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)   
