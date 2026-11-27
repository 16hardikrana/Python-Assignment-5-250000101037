from pathlib import Path

file_path = Path(__file__).with_name("a5_q16_modes.txt")
with file_path.open("w", encoding="utf-8") as file:
    file.write("First version\n")
print("After write mode:")
print(file_path.read_text(encoding="utf-8"))
with file_path.open("a", encoding="utf-8") as file:
    file.write("Second line\n")
print("After append mode:")
print(file_path.read_text(encoding="utf-8"))
