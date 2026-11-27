import os
from pathlib import Path

file_path = Path(__file__).with_name("a5_q44_delete.txt")
file_path.write_text("This file will be deleted.", encoding="utf-8")
print("Exists before delete:", os.path.exists(file_path))
os.remove(file_path)
print("Exists after delete:", os.path.exists(file_path))
