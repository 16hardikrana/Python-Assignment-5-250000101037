import os
from pathlib import Path

given_path = input("Enter path (blank for current file): ").strip()
path = Path(given_path) if given_path else Path(__file__)
if os.path.isfile(path):
    print("This path represents a file")
elif os.path.isdir(path):
    print("This path represents a directory")
else:
    print("Path does not exist")
