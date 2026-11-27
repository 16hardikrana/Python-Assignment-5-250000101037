import os
from pathlib import Path

file_path = Path(__file__).with_name("a5_q50_lifecycle.txt")
file = open(file_path, "w", encoding="utf-8")
file.write("This file is created, read and deleted by the program.")
file.close()
file = open(file_path, "r", encoding="utf-8")
content = file.read()
file.close()
print("File content:", content)
os.remove(file_path)
print("File deleted:", not os.path.exists(file_path))
