from pathlib import Path

file_path = Path(__file__).with_name("a5_q01_sample.txt")
file_path.write_text("Welcome to Python file handling.\nThis is an existing text file.\n", encoding="utf-8")
with file_path.open("r", encoding="utf-8") as file:
    for line in file:
        print(line, end="")
