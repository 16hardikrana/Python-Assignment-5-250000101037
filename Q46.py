import os
from pathlib import Path

given_path = input("Enter directory path (blank for current folder): ").strip()
directory = Path(given_path) if given_path else Path(__file__).parent
if os.path.isdir(directory):
    print("Files and folders in", directory)
    for name in os.listdir(directory):
        print(name)
else:
    print("Directory does not exist")
