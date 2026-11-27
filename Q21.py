from pathlib import Path

file_path = Path(__file__).with_name("a5_q21_read_mode.txt")
file_path.write_text("Opened in read mode.\n", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    print("Read mode content:", file.read())
