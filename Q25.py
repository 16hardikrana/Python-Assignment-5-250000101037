from pathlib import Path

file_path = Path(__file__).with_name("a5_q25_w_plus.txt")
with file_path.open("w+", encoding="utf-8") as file:
    file.write("Content written with w+ mode.\n")
    file.seek(0)
    print("Content read from w+ mode:", file.read())
