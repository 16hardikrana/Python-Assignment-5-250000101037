import os
from pathlib import Path

file_path = Path(__file__).with_name("a5_q41_check.txt")
file_path.write_text("Check existence.", encoding="utf-8")
print("File exists:", os.path.exists(file_path))
print("Is regular file:", os.path.isfile(file_path))
print("Is directory:", os.path.isdir(file_path))
