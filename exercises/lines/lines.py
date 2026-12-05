from importlib.resources import path
from pathlib import Path

file_name_or_path = input("Enter file name: ")
path_obj = Path(file_name_or_path)

if path_obj.exists():
    line_count = 0
    with open(file_name_or_path, 'r') as file:
        for line in file.readlines():
            if line.strip().startswith('#'):
                continue
            elif bool(line.strip()) == False:
                continue
            else:
                line_count += 1
        print(f"Total Code Line: {line_count}.")
else:
    print(f"File withe the path/name '{file_name_or_path}' does not exist.")
    

