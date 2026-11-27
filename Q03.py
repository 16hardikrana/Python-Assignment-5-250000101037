from pathlib import Path

file_path = Path(__file__).with_name("a5_q03_sample.txt")
file_path.write_text("Python file handling is easy.", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    first_ten = file.read(10)
print("First 10 characters:", first_ten)
