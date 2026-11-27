import os
from pathlib import Path
from datetime import datetime

file_path = Path(__file__).with_name("a5_q42_info.txt")
file_path.write_text("File information demo.", encoding="utf-8")
info = os.stat(file_path)
print("File name:", file_path.name)
print("Full path:", file_path.resolve())
print("Size in bytes:", info.st_size)
print("Last modified:", datetime.fromtimestamp(info.st_mtime))
