from pathlib import Path

file_path = Path(__file__).with_name("a5_q27_tell.txt")
file_path.write_text("Python file handling", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    print("Initial position:", file.tell())
    print("First 6 characters:", file.read(6))
    print("Position after read:", file.tell())
