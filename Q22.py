from pathlib import Path

file_path = Path(__file__).with_name("a5_q22_write_mode.txt")
with file_path.open("w", encoding="utf-8") as file:
    file.write("Text written in write mode.\n")
print("Write mode content:", file_path.read_text(encoding="utf-8"))
