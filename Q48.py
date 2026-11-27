import os
from pathlib import Path

file_path = Path(__file__).with_name("a5_q48_size.txt")
file_path.write_text("Size demonstration.", encoding="utf-8")
print("Path exists:", os.path.exists(file_path))
print("File size:", os.path.getsize(file_path), "bytes")
