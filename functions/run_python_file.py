import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args = None):
   try:
      abs_working_dir = os.path.abspath(working_directory)
      abs_file_path = os.path.normpath(os.path.join(abs_working_dir, file_path))
      if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
         return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
      if not os.path.isfile(abs_file_path):
         return f'Error: "{file_path}" does not exist or is not a regular file'
      if not abs_file_path.endswith(".py"):
         return f'Error: "{file_path}" is not a Python file'
      command = ["python", abs_file_path]
      if args != None:
         command.extend(args)
      final = subprocess.run(command,cwd=abs_working_dir, capture_output=True, text=True, timeout=30)
   except Exception as e:
      return f"Error: executing Python file: {e}"
   lines = []
   if final.returncode != 0:
     lines.append(f"Process exited with code {final.returncode}")
   if final.stdout == ""  and final.stderr == "":
      return "No output produced"
   lines.append(f"STDOUT:\n{final.stdout}")
   lines.append(f"STDERR:\n{final.stderr}")
   result = "\n".join(lines)
   return result

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="File path of where the file will be read",
            ),
           "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                   type=types.Type.STRING,
                ),
                description="Optional arguments for the file",
            ),
        },
    ),
)   
