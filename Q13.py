from pathlib import Path

file_path = Path(__file__).with_name("a5_q13_lines.txt")
lines = ["First line\n", "Second line\n", "Third line\n"]
with file_path.open("w", encoding="utf-8") as file:
    file.writelines(lines)
print("Contents written using writelines():")
print(file_path.read_text(encoding="utf-8"))
